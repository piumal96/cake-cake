import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from reportlab.lib.pagesizes import A5
from reportlab.pdfgen import canvas
from db import get_connection

PRIMARY = "#e84393"
SECONDARY = "#fd79a8"
BG = "#fff0f6"
TEXT = "#2d3436"
CARD = "#ffffff"

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_LABEL = ("Segoe UI", 11)
FONT_BTN = ("Segoe UI", 11, "bold")

# ================= LOAD CAKES =================
def get_cakes():
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        SELECT cv.VarietyID, ct.TypeName, cv.VarietyName,
               cv.PricePerKg, cs.Quantity
        FROM CakeVariety cv
        JOIN CakeType ct ON cv.CakeTypeID = ct.CakeTypeID
        JOIN CakeStock cs ON cv.VarietyID = cs.VarietyID
    """)
    rows = cur.fetchall()
    con.close()
    return rows

# MAIN
def launch():
    win = tk.Toplevel()
    win.title("Outlet Sale | Cake & Cake")
    win.geometry("900x600")

    cart = []
    total_amount = tk.DoubleVar(value=0.0)
    cakes = get_cakes()

    # -------- Header --------
    tk.Label(win, text="🛒 Outlet Sale", font=FONT_TITLE).pack(pady=10)

    content = tk.Frame(win)
    content.pack(fill="both", expand=True, padx=20, pady=20)

    # -------- Left Panel --------
    left = tk.LabelFrame(content, text=" Select Cake ")
    left.grid(row=0, column=0, padx=10, pady=10)

    tk.Label(left, text="Cake").grid(row=0, column=0, pady=5)
    variety_cb = ttk.Combobox(left, width=35, state="readonly")
    variety_cb["values"] = [
        f"{c[0]} | {c[1]} - {c[2]} | Rs.{c[3]} | Stock:{c[4]}"
        for c in cakes
    ]
    variety_cb.grid(row=0, column=1, pady=5)

    tk.Label(left, text="Quantity (pcs)").grid(row=1, column=0, pady=5)
    qty_entry = tk.Entry(left)
    qty_entry.grid(row=1, column=1, pady=5)

    # -------- Right Panel --------
    right = tk.LabelFrame(content, text=" Cart ")
    right.grid(row=0, column=1, padx=10, pady=10)

    cart_box = tk.Listbox(right, width=50, height=15)
    cart_box.pack(padx=10, pady=10)

    # -------- Total --------
    tk.Label(content, text="Total Amount", font=FONT_LABEL).grid(row=1, column=0, sticky="e")
    tk.Label(content, textvariable=total_amount, font=("Segoe UI", 16, "bold")).grid(row=1, column=1, sticky="w")

    # -------- Payment --------
    tk.Label(content, text="Payment Method").grid(row=2, column=0, sticky="e")
    payment_cb = ttk.Combobox(content, values=["Cash", "Card"], state="readonly", width=20)
    payment_cb.grid(row=2, column=1, sticky="w")
    payment_cb.current(0)

    # ================= FUNCTIONS =================

    def add_to_cart():
        if not variety_cb.get():
            messagebox.showerror("Error", "Select a cake", parent=win)
            return
        try:
            qty = int(qty_entry.get())
        except:
            messagebox.showerror("Error", "Quantity must be a number", parent=win)
            return

        vid = variety_cb.get().split(" | ")[0]
        cake = next(c for c in cakes if str(c[0]) == vid)

        if qty > cake[4]:
            messagebox.showerror("Stock Error", "Not enough stock", parent=win)
            return

        price = float(cake[3])
        subtotal = qty * price

        cart.append((vid, cake[1], cake[2], qty, price, subtotal))
        cart_box.insert("end", f"{cake[1]} - {cake[2]} | {qty} pcs | Rs.{subtotal:.2f}")

        total_amount.set(total_amount.get() + subtotal)
        qty_entry.delete(0, tk.END)

    def complete_sale():
        if not cart:
            messagebox.showerror("Error", "Cart is empty", parent=win)
            return

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO OutletSale(SaleDate, PaymentType, TotalAmount)
            VALUES(NOW(), %s, %s)
        """, (payment_cb.get(), total_amount.get()))
        sale_id = cur.lastrowid

        for c in cart:
            cur.execute("""
                INSERT INTO OutletSaleDetail
                (SaleID, VarietyID, Quantity, Price, Subtotal)
                VALUES(%s,%s,%s,%s,%s)
            """, (sale_id, c[0], c[3], c[4], c[5]))

            cur.execute("""
                UPDATE CakeStock
                SET Quantity = Quantity - %s
                WHERE VarietyID=%s
            """, (c[3], c[0]))

        cur.execute("""
            INSERT INTO Invoice(OrderID, InvoiceDate, TotalAmount)
            VALUES(%s, NOW(), %s)
        """, (sale_id, total_amount.get()))

        con.commit()
        con.close()

        generate_invoice(sale_id)

        messagebox.showinfo("Sale Complete", f"Sale ID {sale_id}\nInvoice generated", parent=win)
        win.destroy()

    def generate_invoice(sale_id):
        file = f"outlet_invoice_{sale_id}.pdf"
        c = canvas.Canvas(file, pagesize=A5)
        w, h = A5

        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(w/2, h-40, "Cake & Cake")

        y = h - 80
        c.setFont("Helvetica", 10)
        for item in cart:
            c.drawString(30, y, f"{item[1]} - {item[2]} x {item[3]}")
            c.drawRightString(280, y, f"{item[5]:.2f}")
            y -= 15

        c.drawString(30, y-20, f"Total: LKR {total_amount.get():.2f}")
        c.save()

    # -------- Buttons --------
    btn_frame = tk.Frame(content)
    btn_frame.grid(row=3, column=0, columnspan=2, pady=20)

    tk.Button(btn_frame, text="Add to Cart", font=FONT_BTN, command=add_to_cart).pack(side="left", padx=10)
    tk.Button(btn_frame, text="Complete Sale", font=FONT_BTN, command=complete_sale).pack(side="left", padx=10)
