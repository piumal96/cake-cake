import tkinter as tk
import re
from tkinter import ttk, messagebox
import mysql.connector
from datetime import date, timedelta
from tkcalendar import DateEntry
from reportlab.lib.pagesizes import A5
from reportlab.pdfgen import canvas

# ================= THEME =================
PRIMARY = "#e84393"
SECONDARY = "#fd79a8"
BG = "#fff0f6"
TEXT = "#2d3436"
CARD = "#ffffff"

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_LABEL = ("Segoe UI", 11)
FONT_BTN = ("Segoe UI", 11, "bold")

THEME_BG = BG
BTN_COLOR = SECONDARY

# ================= DB =================
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="95Pam@mysql",
        database="cake_outlet"
    )

# ================= MAIN =================
def launch():
    win = tk.Toplevel()
    win.title("Order Cake | Cake & Cake")
    win.geometry("900x650")
    win.configure(bg=BG)

    header = tk.Frame(win, bg=PRIMARY, height=60)
    header.pack(fill="x")
    tk.Label(header, text="🧁 Order Cake", bg=PRIMARY, fg="white", font=FONT_TITLE).pack(pady=10)

    content = tk.Frame(win, bg=BG)
    content.pack(fill="both", expand=True, padx=15, pady=15)

    notebook = ttk.Notebook(content)
    notebook.pack(fill="both", expand=True)

    CustomerTab(notebook)
    order_tab = OrderModule(notebook)

    def on_tab_change(event):
        if event.widget.tab(event.widget.index("current"), "text") == "Order Cake":
            order_tab.refresh_customers()

    notebook.bind("<<NotebookTabChanged>>", on_tab_change)

# ================= CUSTOMER TAB =================
class CustomerTab:
    def __init__(self, notebook):
        self.frame = tk.Frame(notebook, bg=CARD)
        notebook.add(self.frame, text="Customer")
        self.build_form()

    def build_form(self):
        fields = ["Name", "Phone", "Email", "Address"]
        self.entries = {}

        for i, f in enumerate(fields):
            tk.Label(self.frame, text=f, bg=CARD).grid(row=i, column=0, pady=10, padx=20, sticky="w")
            e = ttk.Entry(self.frame, width=35)
            e.grid(row=i, column=1)
            self.entries[f] = e

        ttk.Button(self.frame, text="Save Customer", command=self.save_customer).grid(row=4, column=1, pady=20)

    def save_customer(self):
        name = self.entries["Name"].get().strip()
        phone = self.entries["Phone"].get().strip()
        email = self.entries["Email"].get().strip()
        address = self.entries["Address"].get().strip()

        if not all([name, phone, email, address]):
            messagebox.showerror("Error", "All fields required")
            return
        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror("Error", "Phone must be 10 digits")
            return

        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO Customer(Name, ContactNo, Email, Address) VALUES(%s,%s,%s,%s)",
                    (name, phone, email, address))
        con.commit()
        con.close()

        for e in self.entries.values():
            e.delete(0, tk.END)

        messagebox.showinfo("Success", "Customer registered")
        self.frame.master.select(1)

# ================= ORDER TAB =================
class OrderModule:
    def __init__(self, notebook):
        self.frame = tk.Frame(notebook, bg=THEME_BG)
        notebook.add(self.frame, text="Order Cake")

        self.cart = []
        self.total = 0.0
        self.order_id = None

        self.build_ui()

    def refresh_customers(self):
        self.load_customers()

    def build_ui(self):
        frm = self.frame

        tk.Label(frm, text="Customer", bg=THEME_BG).grid(row=0, column=0)
        self.customer_cb = ttk.Combobox(frm, width=30)
        self.customer_cb.grid(row=0, column=1)
        self.load_customers()

        tk.Label(frm, text="Required Date", bg=THEME_BG).grid(row=0, column=2)
        self.date_entry = DateEntry(frm, date_pattern="yyyy-mm-dd", mindate=date.today()+timedelta(days=7))
        self.date_entry.grid(row=0, column=3)

        tk.Label(frm, text="Cake Type", bg=THEME_BG).grid(row=1, column=0)
        self.type_cb = ttk.Combobox(frm)
        self.type_cb.grid(row=1, column=1)
        self.type_cb.bind("<<ComboboxSelected>>", self.load_varieties)
        self.load_types()

        tk.Label(frm, text="Cake Variety", bg=THEME_BG).grid(row=1, column=2)
        self.variety_cb = ttk.Combobox(frm)
        self.variety_cb.grid(row=1, column=3)

        tk.Label(frm, text="Quantity (Kg)", bg=THEME_BG).grid(row=2, column=0)
        self.qty_kg = tk.Entry(frm)
        self.qty_kg.grid(row=2, column=1)

        tk.Button(frm, text="Add to Cart", bg=BTN_COLOR, fg="white", command=self.add_to_cart).grid(row=3, column=1)

        self.cart_box = tk.Listbox(frm, width=80, height=8)
        self.cart_box.grid(row=4, column=0, columnspan=4)

        self.total_lbl = tk.Label(frm, text="Total: Rs. 0.00", bg=THEME_BG)
        self.total_lbl.grid(row=5, column=3)

        tk.Button(frm, text="Remove Selected Item", bg="#d63031", fg="white",
                  command=self.remove_from_cart).grid(row=5, column=0)

        tk.Label(frm, text="Advance", bg=THEME_BG).grid(row=6, column=2)
        self.advance_entry = tk.Entry(frm)
        self.advance_entry.grid(row=6, column=3)
        self.advance_entry.bind("<KeyRelease>", self.update_balance)

        self.balance_lbl = tk.Label(frm, text="Balance: Rs. 0.00", bg=THEME_BG)
        self.balance_lbl.grid(row=7, column=3)

        self.place_btn = tk.Button(frm, text="Place Order", bg=BTN_COLOR, fg="white", command=self.place_order)
        self.place_btn.grid(row=8, column=1)

        self.confirm_btn = tk.Button(frm, text="Confirm Order", state="disabled", command=self.confirm_order)
        self.confirm_btn.grid(row=8, column=2)

        self.complete_btn = tk.Button(frm, text="Complete & Invoice", state="disabled", command=self.complete_order)
        self.complete_btn.grid(row=8, column=3)

    # -------- DB Loaders --------
    def load_customers(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT CustomerID, Name FROM Customer")
        self.customer_cb["values"] = [f"{r[0]} - {r[1]}" for r in cur.fetchall()]
        con.close()

    def load_types(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT CakeTypeID, TypeName FROM CakeType")
        self.types = cur.fetchall()
        self.type_cb["values"] = [f"{t[0]} - {t[1]}" for t in self.types]
        con.close()

    def load_varieties(self, e):
        type_id = self.type_cb.get().split(" - ")[0]
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT VarietyID, VarietyName, PricePerKg FROM CakeVariety WHERE CakeTypeID=%s",(type_id,))
        self.varieties = cur.fetchall()
        self.variety_cb["values"] = [f"{v[0]} - {v[1]}" for v in self.varieties]
        con.close()

    # -------- Cart --------
    def add_to_cart(self):
        if not self.variety_cb.get(): return
        try:
            qty = float(self.qty_kg.get())
        except:
            return
        vid = self.variety_cb.get().split(" - ")[0]
        v = next(x for x in self.varieties if str(x[0]) == vid)
        price = float(v[2])
        total = qty * price
        self.cart.append((vid, v[1], qty, price, total))
        self.cart_box.insert(tk.END, f"{v[1]} | {qty}kg | Rs.{total:.2f}")
        self.total += total
        self.total_lbl.config(text=f"Total: Rs. {self.total:.2f}")
        self.qty_kg.delete(0, tk.END)

    def update_balance(self, e=None):
        try:
            adv = float(self.advance_entry.get())
            self.balance_lbl.config(text=f"Balance: Rs. {self.total-adv:.2f}")
        except:
            pass

    def remove_from_cart(self):
        if not self.cart_box.curselection(): return
        i = self.cart_box.curselection()[0]
        self.total -= self.cart[i][4]
        self.cart.pop(i)
        self.cart_box.delete(i)
        self.total_lbl.config(text=f"Total: Rs. {self.total:.2f}")
        self.update_balance()

    # -------- Order --------
    def place_order(self):
        if not self.cart: return
        cid = self.customer_cb.get().split(" - ")[0]
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO Orders(CustomerID,RequiredDate,TotalAmount,AdvanceAmount,BalanceAmount,Status) VALUES(%s,%s,%s,0,%s,'PLACED')",
                    (cid,self.date_entry.get(),self.total,self.total))
        self.order_id = cur.lastrowid
        for c in self.cart:
            cur.execute("INSERT INTO OrderItems(OrderID,VarietyID,QuantityKg,Price,LineTotal) VALUES(%s,%s,%s,%s,%s)",
                        (self.order_id,c[0],c[2],c[3],c[4]))
        con.commit()
        con.close()
        self.place_btn.config(state="disabled")
        self.confirm_btn.config(state="normal")
        messagebox.showinfo("Saved", f"Order {self.order_id} created")

    def confirm_order(self):
        adv = float(self.advance_entry.get())
        bal = self.total - adv
        con = get_connection()
        cur = con.cursor()
        cur.execute("UPDATE Orders SET AdvanceAmount=%s,BalanceAmount=%s,Status='CONFIRMED' WHERE OrderID=%s",
                    (adv,bal,self.order_id))
        con.commit()
        con.close()
        self.confirm_btn.config(state="disabled")
        self.complete_btn.config(state="normal")

    def complete_order(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("UPDATE Orders SET Status='COMPLETED' WHERE OrderID=%s",(self.order_id,))
        con.commit()
        con.close()
        self.generate_invoice()
        messagebox.showinfo("Done", "Invoice generated")
        self.reset_order()

    def generate_invoice(self):
        file = f"invoice_{self.order_id}.pdf"
        c = canvas.Canvas(file, pagesize=A5)
        width, height = A5

    # Header
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(width/2, height-40, "Cake & Cake")

        c.setFont("Helvetica", 10)
        c.drawCentredString(width/2, height-60, "Baking is My Therapy")
        c.line(20, height-70, width-20, height-70)

    # Invoice Info
        c.setFont("Helvetica", 9)
        c.drawString(30, height-90, f"Invoice No: {self.order_id}")
        c.drawString(30, height-105, f"Date: {date.today().strftime('%Y-%m-%d')}")

    # Customer
        cust = self.customer_cb.get()
        c.drawString(30, height-120, f"Customer: {cust}")

    # Table Header
        y = height - 150
        c.setFont("Helvetica-Bold", 9)
        c.drawString(30, y, "Cake")
        c.drawString(120, y, "Qty (Kg)")
        c.drawString(180, y, "Price")
        c.drawString(240, y, "Total")
        c.line(20, y-5, width-20, y-5)
    # Items
        y -= 20
        c.setFont("Helvetica", 9)
        for item in self.cart:
            c.drawString(30, y, item[1])              # Cake name
            c.drawString(120, y, str(item[2]))        # Qty
            c.drawString(180, y, f"{item[3]:.2f}")    # Price
            c.drawString(240, y, f"{item[4]:.2f}")    # Line total
            y -= 15

    # Totals
        y -= 10
        c.line(20, y, width-20, y)
        y -= 15

        advance = float(self.advance_entry.get() or 0)
        balance = self.total - advance
        c.drawString(160, y, "Total:")
        c.drawRightString(280, y, f"{self.total:.2f}")

        y -= 15
        c.drawString(160, y, "Advance:")
        c.drawRightString(280, y, f"{advance:.2f}")

        y -= 15
        c.drawString(160, y, "Balance:")
        c.drawRightString(280, y, f"{balance:.2f}")

    # Footer
        y -= 40
        c.setFont("Helvetica-Oblique", 8)
        c.drawCentredString(width/2, y, "Thank you for choosing Cake & Cake!")
        c.drawCentredString(width/2, y-12, "We bake happiness for every occasion.")

        c.save()


    def reset_order(self):
        self.cart.clear()
        self.cart_box.delete(0, tk.END)
        self.total = 0
        self.total_lbl.config(text="Total: Rs. 0.00")
        self.balance_lbl.config(text="Balance: Rs. 0.00")
        self.advance_entry.delete(0, tk.END)
        self.place_btn.config(state="normal")
        self.confirm_btn.config(state="disabled")
        self.complete_btn.config(state="disabled")
