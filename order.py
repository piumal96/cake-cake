# ================== Cake & Cake - Order System ==================
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
import re
from datetime import date, timedelta
from tkcalendar import DateEntry
from reportlab.lib.pagesizes import A5
from reportlab.pdfgen import canvas
from tkinter import simpledialog
from management import FONT_BTN
from db import get_connection



PRIMARY = "#e84393"
SECONDARY = "#fd79a8"
BG = "#fff0f6"
CARD = "#ffffff"
FONT_TITLE = ("Segoe UI", 18, "bold")

THEME_BG = BG
BTN_COLOR = SECONDARY

# ================= MAIN =================
def launch():
    win = tk.Toplevel()
    win.title("Cake & Cake - Order Management")
    win.geometry("1000x700")

    notebook = ttk.Notebook(win)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    customer_tab = CustomerTab(notebook)
    order_tab = OrderModule(notebook)
    view_tab = ViewOrdersTab(notebook)

    def refresh_tabs(e):
        order_tab.load_customers()
        view_tab.load_orders()

    notebook.bind("<<NotebookTabChanged>>", refresh_tabs)

# ================= CUSTOMER TAB =================
class CustomerTab:
    def __init__(self, notebook):
        self.frame = tk.Frame(notebook)
        notebook.add(self.frame, text="Customers")
        self.build()

    def build(self):
        self.entries = {}
        labels = ["Name", "Phone", "Email", "Address"]

        for i, l in enumerate(labels):
            tk.Label(self.frame, text=l).grid(row=i, column=0, padx=20, pady=10, sticky="w")
            e = tk.Entry(self.frame, width=30)
            e.grid(row=i, column=1)
            self.entries[l] = e

        ttk.Button(self.frame, text="Save", command=self.save).grid(row=4, column=1)
        ttk.Button(self.frame, text="Update", command=self.update).grid(row=5, column=1)
        ttk.Button(self.frame, text="Delete", command=self.delete).grid(row=6, column=1)

        self.listbox = tk.Listbox(self.frame, width=40, height=15)
        self.listbox.grid(row=0, column=2, rowspan=7, padx=20)
        self.listbox.bind("<<ListboxSelect>>", self.select)

        self.load()

    def load(self):
        self.listbox.delete(0, tk.END)
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT CustomerID, Name FROM Customer")
        self.data = cur.fetchall()
        for c in self.data:
            self.listbox.insert(tk.END, f"{c[0]} - {c[1]}")
        con.close()

    def select(self, e):
        if not self.listbox.curselection(): return
        cid = self.data[self.listbox.curselection()[0]][0]
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT Name, ContactNo, Email, Address FROM Customer WHERE CustomerID=%s",(cid,))
        row = cur.fetchone()
        con.close()
        for k,v in zip(self.entries.keys(), row):
            self.entries[k].delete(0, tk.END)
            self.entries[k].insert(0, v)

    def save(self):
        name = self.entries["Name"].get().strip()
        phone = self.entries["Phone"].get().strip()
        email = self.entries["Email"].get().strip()
        address = self.entries["Address"].get().strip()
    # -------- Validation --------
        if not name or not phone or not email or not address:
            messagebox.showerror("Error", "All fields are required", parent=self.frame)
            return

        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror("Error", "Contact number must be 10 digits", parent=self.frame)
            return

        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Error", "Invalid email address", parent=self.frame)
            return

        try:
            con = get_connection()
            cur = con.cursor()

            cur.execute("""
                INSERT INTO Customer(Name, ContactNo, Email, Address)
                VALUES (%s, %s, %s, %s)
            """, (name, phone, email, address))

            con.commit()
            con.close()

            # Clear form
            for e in self.entries.values():
                e.delete(0, tk.END)

            self.load()

            messagebox.showinfo("Success", "Customer saved successfully", parent=self.frame)

        except Exception as err:
            messagebox.showerror("Database Error", str(err), parent=self.frame)



    def update(self):
        if not self.listbox.curselection(): return
        cid = self.data[self.listbox.curselection()[0]][0]
        con = get_connection()
        cur = con.cursor()
        cur.execute("UPDATE Customer SET Name=%s,ContactNo=%s,Email=%s,Address=%s WHERE CustomerID=%s",
                    (*[e.get() for e in self.entries.values()], cid))
        con.commit()
        con.close()
        self.load()

    def delete(self):
        if not self.listbox.curselection(): return
        cid = self.data[self.listbox.curselection()[0]][0]
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM Customer WHERE CustomerID=%s",(cid,))
        con.commit()
        con.close()
        self.load()

# ================= CAKE ORDER TAB =================
class OrderModule:
    def __init__(self, notebook):
        self.frame = tk.Frame(notebook)
        notebook.add(self.frame, text="Order Cake")

        self.cart = []
        self.total = 0.0
        self.order_id = None

        self.build_ui()

    def refresh_customers(self):
        self.load_customers()

    # ---------------- UI ----------------
    def build_ui(self):
        frm = self.frame

        # Customer
        tk.Label(frm, text="Customer").grid(row=0, column=0)
        self.customer_cb = ttk.Combobox(frm, width=30)
        self.customer_cb.bind("<KeyRelease>", self.filter_customers)
        self.customer_cb.grid(row=0, column=1)
        self.load_customers()

        # Required Date
        tk.Label(frm, text="Required Date").grid(row=0, column=2)
        self.date_entry = DateEntry(frm, date_pattern="yyyy-mm-dd",
                                   mindate=date.today() + timedelta(days=7))
        self.date_entry.grid(row=0, column=3)

        # Cake Type
        tk.Label(frm, text="Cake Type").grid(row=1, column=0)
        self.type_cb = ttk.Combobox(frm)
        self.type_cb.grid(row=1, column=1)
        self.type_cb.bind("<<ComboboxSelected>>", self.load_varieties)
        self.load_types()

        # Cake Variety
        tk.Label(frm, text="Cake Variety").grid(row=1, column=2)
        self.variety_cb = ttk.Combobox(frm)
        self.variety_cb.grid(row=1, column=3)

        # Quantity
        tk.Label(frm, text="Required Quantity").grid(row=2, column=0)
        self.qty_kg = tk.Entry(frm)
        self.qty_kg.grid(row=2, column=1)

        # Add to cart
        tk.Button(frm, text="Add to Cart",
                  command=self.add_to_cart).grid(row=3, column=1, pady=5)

        # Cart
        self.cart_box = tk.Listbox(frm, width=80, height=8)
        self.cart_box.grid(row=4, column=0, columnspan=4)

        self.total_lbl = tk.Label(frm, text="Total: Rs. 0.00")
        self.total_lbl.grid(row=5, column=3, sticky="e")

        tk.Button(frm, text="Remove Selected Item",
                  command=self.remove_from_cart).grid(row=5, column=0, sticky="w")

        # Advance payment
        # tk.Label(frm, text="Advance Payment", bg=THEME_BG).grid(row=6, column=2)
        # self.advance_entry = tk.Entry(frm)
        # self.advance_entry.grid(row=6, column=3)
        # self.advance_entry.bind("<KeyRelease>", self.update_balance)

        # self.balance_lbl = tk.Label(frm, text="Balance: Rs. 0.00", bg=THEME_BG)
        # self.balance_lbl.grid(row=7, column=3, sticky="e")

        # Buttons
        self.place_btn = tk.Button(
            frm, text="Place Order",
            font=FONT_BTN,
            command=self.place_order
        )
        self.place_btn.grid(row=8, column=1, pady=15)

        self.view_btn = tk.Button(
            frm, text="View Order Details",
            font=FONT_BTN,
            command=lambda: self.frame.master.select(2)
        )
        self.view_btn.grid(row=8, column=2, pady=15)

    # ---------------- Loaders ----------------
    def load_customers(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT CustomerID, Name FROM Customer")
        self.all_customers = cur.fetchall()   # store full list
        self.customer_cb["values"] = [f"{r[0]} - {r[1]}" for r in self.all_customers]
        con.close()

    def filter_customers(self, event):
        value = self.customer_cb.get().lower()

        if value == "":
            data = self.all_customers
        else:
            data = [c for c in self.all_customers if value in c[1].lower()]

        self.customer_cb["values"] = [f"{c[0]} - {c[1]}" for c in data]

    def load_types(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT CakeTypeID, TypeName FROM CakeType")
        self.types = cur.fetchall()
        self.type_cb["values"] = [f"{t[0]} - {t[1]}" for t in self.types]
        con.close()

    def load_varieties(self, e):
        self.selected_type_name = self.type_cb.get().split(" - ")[1]  # store cake type name

        type_id = self.type_cb.get().split(" - ")[0]
        con = get_connection()
        cur = con.cursor()
        cur.execute(
            "SELECT VarietyID, VarietyName, PricePerKg FROM CakeVariety WHERE CakeTypeID=%s",
            (type_id,)
        )
        self.varieties = cur.fetchall()
        self.variety_cb["values"] = [f"{v[0]} - {v[1]}" for v in self.varieties]
        con.close()


    # ---------------- Cart ----------------
    def add_to_cart(self):
        if not self.type_cb.get() or not self.variety_cb.get():
            messagebox.showerror("Error", "Select cake type and variety", parent=self.frame)
            return

        try:
            qty = int(self.qty_kg.get())
            if qty <= 0:
                raise
        except:
            messagebox.showerror("Error", "Enter valid number of pieces", parent=self.frame)
            return

        # Get selected cake type & variety names
        cake_type = self.type_cb.get().split(" - ")[1]
        vid, variety_name = self.variety_cb.get().split(" - ")

        # Get price
        v = next(x for x in self.varieties if str(x[0]) == vid)
        price = float(v[2])   # price per piece
        line_total = qty * price

        # Store in cart
        self.cart.append((vid, cake_type, variety_name, qty, price, line_total))

        # Show in POS cart
        self.cart_box.insert(
            tk.END,
            f"{cake_type} - {variety_name} | {qty} pcs × Rs.{price:.2f} = Rs.{line_total:.2f}"
        )

        self.total += line_total
        self.total_lbl.config(text=f"Total: Rs. {self.total:.2f}")

        # Clear inputs
        self.qty_kg.delete(0, tk.END)
        self.variety_cb.set("")

    def update_balance(self, e=None):
        try:
            adv = float(self.advance_entry.get())
            self.balance_lbl.config(text=f"Balance: Rs. {self.total - adv:.2f}")
        except:
            self.balance_lbl.config(text=f"Balance: Rs. {self.total:.2f}")

    def remove_from_cart(self):
        if not self.cart_box.curselection():
            return
        i = self.cart_box.curselection()[0]
        self.total -= self.cart[i][4]
        self.cart.pop(i)
        self.cart_box.delete(i)
        self.total_lbl.config(text=f"Total: Rs. {self.total:.2f}")
        self.update_balance()

    # ---------------- Order ----------------
    def place_order(self):
        if not self.cart:
            messagebox.showerror("Error", "Cart is empty", parent=self.frame)
            return

        if not self.customer_cb.get():
            messagebox.showerror("Error", "Select a customer", parent=self.frame)
            return

        cid = self.customer_cb.get().split(" - ")[0]

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO Orders(CustomerID, RequiredDate, TotalAmount, AdvanceAmount, BalanceAmount, Status)
            VALUES (%s,%s,%s,0,%s,'PLACED')
        """, (cid, self.date_entry.get(), self.total, self.total))

        self.order_id = cur.lastrowid

        for c in self.cart:
            cur.execute("""
                INSERT INTO OrderItems
                (OrderID, VarietyID, QuantityKg, Price, LineTotal)
                VALUES (%s,%s,%s,%s,%s)
            """, (
                self.order_id,
                c[0],   # VarietyID
                c[3],   # Quantity (pieces)
                c[4],   # Price per piece
                c[5]    # Line total
            ))


        con.commit()
        con.close()

        messagebox.showinfo(
            "Order Placed",
            f"Your order has been placed successfully.\n\n"
            f"Order ID: {self.order_id}\n\n"
            "Please do the advance payment to confirm the order.", parent=self.frame
        )

        # Clear after save
        self.cart.clear()
        self.cart_box.delete(0, tk.END)
        self.total = 0
        self.total_lbl.config(text="Total: Rs. 0.00")
        self.balance_lbl.config(text="Balance: Rs. 0.00")
        self.advance_entry.delete(0, tk.END)

# ================= VIEW ORDERS TAB =================
class ViewOrdersTab:
    def __init__(self, notebook):
        self.frame = tk.Frame(notebook)
        notebook.add(self.frame, text="View Orders")

        self.build_ui()
        self.load_orders()

    # -------------------------------------------------
    def build_ui(self):
        columns = ("OrderID", "Customer", "RequiredDate",
                   "Total", "Advance", "Balance", "Status")

        self.tree = ttk.Treeview(
            self.frame, columns=columns, show="headings", height=15
        )

        for c in columns:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=120)

        # Status colors
        # self.tree.tag_configure("CONFIRMED", background="#dff9fb")
        # self.tree.tag_configure("PLACED", background="#fffbe6")
        # self.tree.tag_configure("COMPLETED", background="#dfe6e9")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        btn_frame = tk.Frame(self.frame)
        btn_frame.pack(pady=10)

        tk.Button(
            btn_frame, text="Confirm Order",
            command=self.confirm_order
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            btn_frame, text="Complete Order",
            command=self.complete_order
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            btn_frame, text="Generate Invoice",
            command=self.generate_invoice_for_selected
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            btn_frame, text="View Order Details",
            command=self.view_details
        ).grid(row=0, column=3, padx=5)

    # -------------------------------------------------
    def load_orders(self):
        self.tree.delete(*self.tree.get_children())

        con = get_connection()
        cur = con.cursor()

        # CONFIRMED first, then PLACED, then COMPLETED
        cur.execute("""
            SELECT o.OrderID, c.Name, o.RequiredDate,
                   o.TotalAmount, o.AdvanceAmount,
                   o.BalanceAmount, o.Status
            FROM Orders o
            JOIN Customer c ON o.CustomerID = c.CustomerID
            ORDER BY
                CASE o.Status
                    WHEN 'CONFIRMED' THEN 1
                    WHEN 'PLACED' THEN 2
                    WHEN 'COMPLETED' THEN 3
                END,
                o.OrderID DESC
        """)

        for row in cur.fetchall():
            status = row[6]
            self.tree.insert("", "end", values=row, tags=(status,))

        con.close()

    # -------------------------------------------------
    def get_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showerror("Error", "Select an order", parent=self.frame)
            return None
        return self.tree.item(sel[0])["values"]

    # -------------------------------------------------
    def confirm_order(self):
        data = self.get_selected()
        if not data:
            return

        order_id, _, _, total, _, _, status = data

        if status != "PLACED":
            messagebox.showerror(
                "Error", "Only PLACED orders can be confirmed", parent=self.frame
            )
            return

        adv = simpledialog.askfloat(
            "Advance Payment", "Enter advance amount", parent=self.frame
        )
        if adv is None:
            return

        balance = float(total) - adv

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            UPDATE Orders
            SET AdvanceAmount=%s,
                BalanceAmount=%s,
                Status='CONFIRMED'
            WHERE OrderID=%s
        """, (adv, balance, order_id))

        cur.execute("""
            INSERT INTO Payment(OrderID, PaymentDate, PaymentType, Amount)
            VALUES(%s, NOW(), 'ADVANCE', %s)
        """, (order_id, adv))

        con.commit()
        con.close()

        self.load_orders()

    # -------------------------------------------------
    def complete_order(self):
        data = self.get_selected()
        if not data:
            return

        order_id, _, _, total, advance, balance, status = data

        if status != "CONFIRMED":
            messagebox.showerror(
                "Error", "Only CONFIRMED orders can be completed", parent=self.frame
            )
            return

        pay = simpledialog.askfloat(
            "Balance Payment",
            f"Balance to pay: Rs. {balance}\nEnter received amount:",
            parent=self.frame
        )

        if pay is None or pay < float(balance):
            messagebox.showerror(
                "Error", "Full balance must be paid", parent=self.frame
            )
            return

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO Payment(OrderID, PaymentDate, PaymentType, Amount)
            VALUES(%s, NOW(), 'BALANCE', %s)
        """, (order_id, pay))

        cur.execute("""
            UPDATE Orders
            SET BalanceAmount=0,
                Status='COMPLETED'
            WHERE OrderID=%s
        """, (order_id,))

        con.commit()
        con.close()

        self.load_orders()

    # -------------------------------------------------
    def generate_invoice_for_selected(self):
        data = self.get_selected()
        if not data:
            return
        self.generate_invoice(data[0])

    # -------------------------------------------------
    def view_details(self):
        data = self.get_selected()
        if not data:
            return

        order_id = data[0]

        con = get_connection()
        cur = con.cursor(dictionary=True)

        cur.execute("""
            SELECT o.OrderID, o.OrderDate, o.RequiredDate,
                   o.TotalAmount, o.AdvanceAmount,
                   o.BalanceAmount, o.Status,
                   c.Name
            FROM Orders o
            JOIN Customer c ON o.CustomerID=c.CustomerID
            WHERE o.OrderID=%s
        """, (order_id,))
        order = cur.fetchone()

        cur.execute("""
            SELECT ct.TypeName, cv.VarietyName,
                   oi.QuantityKg, oi.LineTotal
            FROM OrderItems oi
            JOIN CakeVariety cv ON oi.VarietyID=cv.VarietyID
            JOIN CakeType ct ON cv.CakeTypeID=ct.CakeTypeID
            WHERE oi.OrderID=%s
        """, (order_id,))
        items = cur.fetchall()

        con.close()

        text = f"""
Order ID      : {order['OrderID']}
Customer      : {order['Name']}
Order Date    : {order['OrderDate']}
Required Date : {order['RequiredDate']}
Status        : {order['Status']}

---------------- ORDER ITEMS ----------------
"""

        for i in items:
            text += f"{i['TypeName']} - {i['VarietyName']}  x {i['QuantityKg']}  Rs.{i['LineTotal']:.2f}\n"

        text += f"""
--------------------------------------------
Total   : Rs.{order['TotalAmount']:.2f}
Advance : Rs.{order['AdvanceAmount']:.2f}
Balance : Rs.{order['BalanceAmount']:.2f}
"""

        messagebox.showinfo("Order Details", text, parent=self.frame)
