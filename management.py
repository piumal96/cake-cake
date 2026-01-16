import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal
import mysql.connector
from datetime import date, datetime
from tkcalendar import DateEntry
from collections import defaultdict
from db import get_connection


LOW_STOCK = 5

PRIMARY = "#e84393"
SECONDARY = "#fd79a8"
BG = "#fff0f6"
TEXT = "#2d3436"
CARD = "#ffffff"
#LOW_STOCK = "#d63031" 

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_LABEL = ("Segoe UI", 11)
FONT_BTN = ("Segoe UI", 11, "bold")


# ---------------- MAIN WINDOW ----------------
def launch():
    root = tk.Toplevel()
    root.title("Cake & Ingredient Management - Cake & Cake")
    root.geometry("1000x600")
    # Header
    tk.Label(
        root, text="🧁 Cake & Ingredients Management",
        font=FONT_TITLE
    ).pack(pady=10)

    content = tk.Frame(root)
    content.pack(fill="both", expand=True, padx=20, pady=20)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    CakeMasterTab(notebook)
    IngredientTab(notebook)
    RecipeTab(notebook)
    #AvailabilityTab(notebook)
    CakeStockTab(notebook)
    ProductionTab(notebook)


# CAKE MASTER (Type + Variety)

class CakeMasterTab:
    def __init__(self, notebook):
        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="Cake Master")

        # ========== LEFT: CAKE TYPES ==========
        left = tk.LabelFrame(self.frame, text="Cake Types", padx=10, pady=10)
        left.grid(row=0, column=0, padx=10, pady=10, sticky="ns")

        ttk.Label(left, text="Type Name").grid(row=0, column=0)
        self.type_name = ttk.Entry(left, width=25)
        self.type_name.grid(row=0, column=1, pady=5)

        ttk.Button(left, text="Add Type", command=self.add_type).grid(row=1, column=0, pady=5)
        ttk.Button(left, text="Update", command=self.update_type).grid(row=1, column=1)
        ttk.Button(left, text="Delete", command=self.delete_type).grid(row=2, column=0, columnspan=2, pady=5)

        self.type_list = tk.Listbox(left, height=15, width=35)
        self.type_list.grid(row=3, column=0, columnspan=2, pady=10)
        self.type_list.bind("<<ListboxSelect>>", self.select_type)

        # ========== RIGHT: VARIETIES ==========
        right = tk.LabelFrame(self.frame, text="Cake Varieties", padx=10, pady=10)
        right.grid(row=0, column=1, padx=10, pady=10)

        ttk.Label(right, text="Cake Type").grid(row=0, column=0)
        self.type_combo = ttk.Combobox(right, width=30, state="readonly")
        self.type_combo.grid(row=0, column=1, pady=5)

        ttk.Label(right, text="Variety Name").grid(row=1, column=0)
        self.var_name = ttk.Entry(right, width=30)
        self.var_name.grid(row=1, column=1)

        ttk.Label(right, text="Price").grid(row=2, column=0)
        self.price = ttk.Entry(right, width=30)
        self.price.grid(row=2, column=1)

        ttk.Button(right, text="Add", command=self.add_variety).grid(row=3, column=0)
        ttk.Button(right, text="Update", command=self.update_variety).grid(row=3, column=1)
        ttk.Button(right, text="Delete", command=self.delete_variety).grid(row=4, column=0, columnspan=2)

        self.var_list = tk.Listbox(right, height=15, width=50)
        self.var_list.grid(row=5, column=0, columnspan=2, pady=10)
        self.var_list.bind("<<ListboxSelect>>", self.select_variety)

        self.load_types()
        self.load_varieties()

    # ---------------- TYPES ----------------
    def load_types(self):
        self.type_list.delete(0, tk.END)
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT CakeTypeID, TypeName FROM CakeType")
        self.types = cur.fetchall()
        for t in self.types:
            self.type_list.insert(tk.END, f"{t[0]} - {t[1]}")
        self.type_combo["values"] = [f"{t[0]} - {t[1]}" for t in self.types]
        con.close()

    def add_type(self):
        name = self.type_name.get()
        if not name:
            return
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO CakeType(TypeName) VALUES(%s)", (name,))
        con.commit()
        con.close()
        self.type_name.delete(0, tk.END)
        self.load_types()

    def select_type(self, e):
        if not self.type_list.curselection():
            return
        self.selected_type = self.types[self.type_list.curselection()[0]]
        self.type_name.delete(0, tk.END)
        self.type_name.insert(0, self.selected_type[1])

    def update_type(self):
        if not hasattr(self, "selected_type"):
            return
        con = get_connection()
        cur = con.cursor()
        cur.execute("UPDATE CakeType SET TypeName=%s WHERE CakeTypeID=%s",
                    (self.type_name.get(), self.selected_type[0]))
        con.commit()
        con.close()
        self.load_types()

    def delete_type(self):
        if not hasattr(self, "selected_type"):
            return
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM CakeType WHERE CakeTypeID=%s", (self.selected_type[0],))
        con.commit()
        con.close()
        self.load_types()

    # ---------------- VARIETIES ----------------
    def load_varieties(self):
        self.var_list.delete(0, tk.END)
        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            SELECT v.VarietyID, t.TypeName, v.VarietyName, v.PricePerKg
            FROM CakeVariety v
            JOIN CakeType t ON v.CakeTypeID=t.CakeTypeID
        """)
        self.vars = cur.fetchall()
        for v in self.vars:
            self.var_list.insert(tk.END, f"{v[0]} - {v[1]} - {v[2]} - Rs.{v[3]}")
        con.close()

    def add_variety(self):
        if not self.type_combo.get():
            return
        type_id = self.type_combo.get().split(" - ")[0]
        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            INSERT INTO CakeVariety(CakeTypeID,VarietyName,PricePerKg)
            VALUES(%s,%s,%s)
        """, (type_id, self.var_name.get(), self.price.get()))
        con.commit()
        con.close()
        self.load_varieties()

    def select_variety(self, e):
        if not self.var_list.curselection():
            return
        self.selected_var = self.vars[self.var_list.curselection()[0]]
        self.var_name.delete(0, tk.END)
        self.var_name.insert(0, self.selected_var[2])
        self.price.delete(0, tk.END)
        self.price.insert(0, self.selected_var[3])

    def update_variety(self):
        if not hasattr(self, "selected_var"):
            return
        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            UPDATE CakeVariety SET VarietyName=%s, PricePerKg=%s
            WHERE VarietyID=%s
        """, (self.var_name.get(), self.price.get(), self.selected_var[0]))
        con.commit()
        con.close()
        self.load_varieties()

    def delete_variety(self):
        if not hasattr(self, "selected_var"):
            return
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM CakeVariety WHERE VarietyID=%s", (self.selected_var[0],))
        con.commit()
        con.close()
        self.load_varieties()


# INGREDIENT MANAGEMENT

class IngredientTab:
    def __init__(self, notebook):
        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="Ingredients")

        form = tk.Frame(self.frame)
        form.pack(pady=10)

        # ---------------- Form ----------------
        tk.Label(form, text="Ingredient Name").grid(row=0, column=0, sticky="w")
        self.name = ttk.Entry(form, width=25)
        self.name.grid(row=0, column=1, padx=5)

        tk.Label(form, text="Quantity").grid(row=1, column=0, sticky="w")
        self.qty = ttk.Entry(form, width=10)
        self.qty.grid(row=1, column=1, sticky="w")

        tk.Label(form, text="Unit").grid(row=1, column=2, sticky="w")
        self.unit = ttk.Combobox(form, width=8, values=["kg", "g", "l", "ml", "pcs"], state="readonly")
        self.unit.grid(row=1, column=3, padx=5)
        self.unit.current(0)

        ttk.Button(form, text="Add / Update Stock", command=self.save).grid(row=2, column=0, columnspan=4, pady=10)

        # ---------------- Table ----------------
        self.table = ttk.Treeview(
            self.frame,
            columns=("name", "qty", "unit"),
            show="headings",
            height=15
        )
        self.table.heading("name", text="Ingredient")
        self.table.heading("qty", text="Available Qty")
        self.table.heading("unit", text="Unit")

        self.table.column("name", width=200)
        self.table.column("qty", width=100, anchor="center")
        self.table.column("unit", width=80, anchor="center")

        self.table.pack(fill="both", expand=True, padx=10, pady=10)

        self.load()

    # ---------------- Save / Update ----------------
    def save(self):
        name = self.name.get().strip()
        qty = self.qty.get().strip()
        unit = self.unit.get()

        if not name or not qty:
            messagebox.showerror("Error", "Enter ingredient name and quantity", parent=self.frame)
            return

        try:
            qty = float(qty)
        except:
            messagebox.showerror("Error", "Quantity must be numeric", parent=self.frame)
            return

        con = get_connection()
        cur = con.cursor()

        # Insert ingredient if new
        cur.execute("""
            INSERT INTO Ingredient(IngredientName, Unit)
            VALUES(%s,%s)
            ON DUPLICATE KEY UPDATE Unit=%s
        """, (name, unit, unit))

        # Get ingredient ID
        cur.execute("SELECT IngredientID FROM Ingredient WHERE IngredientName=%s", (name,))
        ing_id = cur.fetchone()[0]

        # Update stock
        cur.execute("""
            INSERT INTO IngredientStock(IngredientID, Quantity)
            VALUES(%s,%s)
            ON DUPLICATE KEY UPDATE Quantity = Quantity + VALUES(Quantity)
        """, (ing_id, qty))

        con.commit()
        con.close()

        self.name.delete(0, tk.END)
        self.qty.delete(0, tk.END)

        self.load()
        messagebox.showinfo("Success", "Stock updated successfully", parent=self.frame)

    # ---------------- Load Stock ----------------
    def load(self):
        for r in self.table.get_children():
            self.table.delete(r)

        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            SELECT i.IngredientName, s.Quantity, i.Unit
            FROM IngredientStock s
            JOIN Ingredient i ON s.IngredientID = i.IngredientID
            ORDER BY i.IngredientName
        """)

        for row in cur.fetchall():
            self.table.insert("", tk.END, values=row)

        con.close()



# RECIPE MANAGEMENT

class RecipeTab:
    def __init__(self, notebook):
        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="Recipes")

        self.build_ui()
        self.load_varieties()
        self.load_ingredients()

    # ================= UI =================
    def build_ui(self):
        top = ttk.Frame(self.frame)
        top.pack(pady=10)

        ttk.Label(top, text="Cake Variety").grid(row=0, column=0, padx=5)
        self.variety_cb = ttk.Combobox(top, width=35, state="readonly")
        self.variety_cb.grid(row=0, column=1, padx=5)

        ttk.Label(top, text="Ingredient").grid(row=1, column=0, padx=5)
        self.ing_cb = ttk.Combobox(top, width=35, state="readonly")
        self.ing_cb.grid(row=1, column=1, padx=5)

        ttk.Label(top, text="Required Quantity").grid(row=2, column=0, padx=5)
        self.qty_entry = ttk.Entry(top, width=20)
        self.qty_entry.grid(row=2, column=1, sticky="w")

        self.unit_lbl = ttk.Label(top, text="")
        self.unit_lbl.grid(row=2, column=1, sticky="e", padx=10)

        self.ing_cb.bind("<<ComboboxSelected>>", self.update_unit)

        btns = ttk.Frame(top)
        btns.grid(row=3, column=1, pady=10)

        ttk.Button(btns, text="Add", command=self.add).pack(side="left", padx=5)
        ttk.Button(btns, text="Update", command=self.update).pack(side="left", padx=5)
        ttk.Button(btns, text="View Recipe", command=self.load_recipe).pack(side="left", padx=5)

        # Recipe Table
        self.tree = ttk.Treeview(
            self.frame,
            columns=("cake", "ingredient", "qty", "unit"),
            show="headings",
            height=12
        )
        self.tree.heading("cake", text="Cake")
        self.tree.heading("ingredient", text="Ingredient")
        self.tree.heading("qty", text="Required Qty")
        self.tree.heading("unit", text="Unit")

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.load_selected)

    # ================= Load Data =================
    def load_varieties(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            SELECT cv.VarietyID, ct.TypeName, cv.VarietyName
            FROM CakeVariety cv
            JOIN CakeType ct ON cv.CakeTypeID=ct.CakeTypeID
        """)
        self.varieties = cur.fetchall()
        self.variety_cb["values"] = [f"{v[1]} - {v[2]}" for v in self.varieties]
        con.close()

    def load_ingredients(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT IngredientID, IngredientName, Unit FROM Ingredient")
        self.ingredients = cur.fetchall()
        self.ing_cb["values"] = [i[1] for i in self.ingredients]
        con.close()

    def update_unit(self, e):
        ing = self.ing_cb.get()
        for i in self.ingredients:
            if i[1] == ing:
                self.unit_lbl.config(text=i[2])
                break

    # ================= Recipe =================
    def get_recipe_id(self, variety_name):
        for v in self.varieties:
            if f"{v[1]} - {v[2]}" == variety_name:
                variety_id = v[0]

        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT RecipeID FROM Recipe WHERE VarietyID=%s", (variety_id,))
        row = cur.fetchone()

        if row:
            rid = row[0]
        else:
            cur.execute("INSERT INTO Recipe(VarietyID) VALUES(%s)", (variety_id,))
            rid = cur.lastrowid
            con.commit()

        con.close()
        return rid, variety_id

    def get_ingredient_id(self):
        for i in self.ingredients:
            if i[1] == self.ing_cb.get():
                return i[0], i[2]

    # ================= Add =================
    def add(self):
        if not self.variety_cb.get() or not self.ing_cb.get() or not self.qty_entry.get():
            messagebox.showerror("Error", "Fill all fields", parent=self.frame)
            return

        try:
            qty = float(self.qty_entry.get())
        except:
            messagebox.showerror("Error", "Quantity must be numeric", parent=self.frame)
            return

        recipe_id, _ = self.get_recipe_id(self.variety_cb.get())
        ing_id, _ = self.get_ingredient_id()

        con = get_connection()
        cur = con.cursor()

        try:
            cur.execute("""
                INSERT INTO RecipeIngredient(RecipeID, IngredientID, QtyPerKg)
                VALUES(%s,%s,%s)
            """, (recipe_id, ing_id, qty))
            con.commit()
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "Ingredient already exists. Use Update.", parent=self.frame)
        con.close()
        self.load_recipe()

    # ================= Update =================
    def update(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showerror("Error", "Select item from table", parent=self.frame)
            return

        try:
            qty = float(self.qty_entry.get())
        except:
            messagebox.showerror("Error", "Invalid quantity", parent=self.frame)
            return

        rid = sel[0]
        con = get_connection()
        cur = con.cursor()
        cur.execute("UPDATE RecipeIngredient SET QtyPerKg=%s WHERE RecipeIngredientID=%s", (qty, rid))
        con.commit()
        con.close()
        self.load_recipe()

    # ================= View =================
    def load_recipe(self):
        self.tree.delete(*self.tree.get_children())

        if not self.variety_cb.get():
            return

        recipe_id, _ = self.get_recipe_id(self.variety_cb.get())

        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            SELECT ri.RecipeIngredientID,
                   ct.TypeName, cv.VarietyName,
                   i.IngredientName, ri.QtyPerKg, i.Unit
            FROM RecipeIngredient ri
            JOIN Recipe r ON ri.RecipeID=r.RecipeID
            JOIN CakeVariety cv ON r.VarietyID=cv.VarietyID
            JOIN CakeType ct ON cv.CakeTypeID=ct.CakeTypeID
            JOIN Ingredient i ON ri.IngredientID=i.IngredientID
            WHERE ri.RecipeID=%s
        """, (recipe_id,))

        for r in cur.fetchall():
            cake = f"{r[1]} - {r[2]}"
            self.tree.insert("", "end", iid=r[0], values=(cake, r[3], r[4], r[5]))

        con.close()

    # ================= Load Selected =================
    def load_selected(self, e):
        sel = self.tree.selection()
        if not sel:
            return
        qty = self.tree.item(sel[0])["values"][2]
        self.qty_entry.delete(0, "end")
        self.qty_entry.insert(0, qty)


# ================= CAKE STOCK TAB =================
class CakeStockTab:
    LOW_STOCK = 5

    def __init__(self, notebook):
        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="Cake Stock")

        self.build_ui()
        self.load_stock()
        self.load_requests()

    # ---------------- UI ----------------
    def build_ui(self):
        container = tk.Frame(self.frame)
        container.pack(fill="both", expand=True)

        canvas = tk.Canvas(container)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.content = ttk.Frame(canvas)

        self.content.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=self.content, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # -------- STOCK TABLE --------
        ttk.Label(self.content, text="Cake Stock (Total Available)",
                  font=("Segoe UI", 12, "bold")).pack(pady=5)

        cols = ("Cake", "Total Stock")
        self.stock_tree = ttk.Treeview(self.content, columns=cols, show="headings", height=6)
        for c in cols:
            self.stock_tree.heading(c, text=c)
            self.stock_tree.column(c, width=250)

        self.stock_tree.tag_configure("low", foreground="red")
        self.stock_tree.pack(fill="x", padx=10)

        # -------- REQUEST SECTION --------
        req = ttk.LabelFrame(self.content, text="Outlet Cake Requests")
        req.pack(fill="x", padx=10, pady=10)

        ttk.Label(req, text="Cake").grid(row=0, column=0, padx=5)
        self.req_cb = ttk.Combobox(req, width=40)
        self.req_cb.grid(row=0, column=1)

        ttk.Label(req, text="Quantity").grid(row=0, column=2)
        self.req_qty = ttk.Entry(req)
        self.req_qty.grid(row=0, column=3)

        ttk.Label(req, text="Required Date").grid(row=1, column=0)
        self.req_date = DateEntry(req, date_pattern="yyyy-mm-dd")
        self.req_date.grid(row=1, column=1)

        ttk.Button(req, text="Send Request", command=self.request_stock)\
            .grid(row=1, column=3, pady=5)

        # -------- REQUEST TABLE --------
        cols = ("ID", "Cake", "Qty", "Required Date", "Status")
        self.req_tree = ttk.Treeview(self.content, columns=cols, show="headings", height=6)
        for c in cols:
            self.req_tree.heading(c, text=c)
            self.req_tree.column(c, width=160)

        self.req_tree.pack(fill="x", padx=10, pady=5)

        ttk.Button(self.content, text="Complete Request",
                   command=self.complete_request).pack(pady=10)

    # ---------------- LOADERS ----------------
    def load_stock(self):
        self.stock_tree.delete(*self.stock_tree.get_children())
        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            SELECT ct.TypeName, cv.VarietyName,
                   IFNULL(SUM(cs.Quantity),0) AS TotalQty
            FROM CakeVariety cv
            JOIN CakeType ct ON cv.CakeTypeID = ct.CakeTypeID
            LEFT JOIN CakeStock cs ON cv.VarietyID = cs.VarietyID
            GROUP BY cv.VarietyID
        """)
        rows = cur.fetchall()

        self.variety_map = {}
        names = []

        for t, v, qty in rows:
            name = f"{t} - {v}"
            names.append(name)
            self.variety_map[name] = (t, v)
            tag = "low" if qty <= self.LOW_STOCK else ""
            self.stock_tree.insert("", "end", values=(name, qty), tags=(tag,))

        self.req_cb["values"] = names
        con.close()

    def load_requests(self):
        self.req_tree.delete(*self.req_tree.get_children())
        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            SELECT r.RequestID, ct.TypeName, cv.VarietyName,
                   r.Qty, r.RequiredDate, r.Status
            FROM CakeRequest r
            JOIN CakeVariety cv ON r.VarietyID=cv.VarietyID
            JOIN CakeType ct ON cv.CakeTypeID=ct.CakeTypeID
            ORDER BY r.RequestID DESC
        """)

        for r in cur.fetchall():
            self.req_tree.insert("", "end",
                values=(r[0], f"{r[1]} - {r[2]}", r[3], r[4], r[5])
            )
        con.close()

    # ---------------- REQUEST FLOW ----------------
    def request_stock(self):
        if not self.req_cb.get():
            messagebox.showerror("Error", "Select a cake variety", parent=self.frame)
            return

        qty_text = self.req_qty.get().strip()
        if not qty_text:
            messagebox.showerror("Error", "Enter quantity", parent=self.frame)
            return

        try:
            qty = int(qty_text)
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a positive number", parent=self.frame)
            return

        required_date = self.req_date.get()
        cake = self.req_cb.get()
        variety_name = cake.split(" - ")[1]

        con = get_connection()
        cur = con.cursor()

        cur.execute("""
            INSERT INTO CakeRequest (VarietyID, Qty, RequiredDate)
            SELECT VarietyID, %s, %s
            FROM CakeVariety
            WHERE VarietyName = %s
        """, (qty, required_date, variety_name))

        con.commit()
        con.close()

        self.req_qty.delete(0, tk.END)
        self.load_requests()

        messagebox.showinfo(
            "Request Sent",
            f"Request created for {cake}\nQuantity: {qty}",
            parent=self.frame
        )


    # ---------------- COMPLETE REQUEST ----------------
    def complete_request(self):
        sel = self.req_tree.selection()
        if not sel:
            return

        rid, cake, qty, _, status = self.req_tree.item(sel[0])["values"]
        if status != "REQUESTED":
            return

        # -------- POPUP --------
        top = tk.Toplevel(self.frame)
        top.title("Complete Cake Request")

        ttk.Label(top, text="Cake").grid(row=0, column=0, padx=5)
        ttk.Entry(top, state="readonly", width=40,
                  textvariable=tk.StringVar(value=cake))\
            .grid(row=0, column=1)

        ttk.Label(top, text="Quantity").grid(row=1, column=0)
        ttk.Entry(top, state="readonly",
                  textvariable=tk.StringVar(value=qty))\
            .grid(row=1, column=1)

        ttk.Label(top, text="Manufacture Date").grid(row=2, column=0)
        mfg = DateEntry(top, date_pattern="yyyy-mm-dd")
        mfg.grid(row=2, column=1)

        ttk.Label(top, text="Expiry Date").grid(row=3, column=0)
        exp = DateEntry(top, date_pattern="yyyy-mm-dd")
        exp.grid(row=3, column=1)

        def finish():
            con = get_connection()
            cur = con.cursor()

            cur.execute("""
                INSERT INTO CakeStock(VarietyID, Quantity, MfgDate, ExpDate)
                SELECT VarietyID, %s, %s, %s FROM CakeVariety
                WHERE VarietyName=%s
            """, (qty, mfg.get(), exp.get(), cake.split(" - ")[1]))

            cur.execute("""
                UPDATE CakeRequest SET Status='COMPLETED'
                WHERE RequestID=%s
            """, (rid,))

            con.commit()
            con.close()

            self.load_stock()
            self.load_requests()
            top.destroy()

        ttk.Button(top, text="Update Stock", command=finish)\
            .grid(row=4, column=1, pady=10)

# ================= PRODUCTION TAB =================
class ProductionTab:
    def __init__(self, notebook):
        self.frame = ttk.Frame(notebook)
        notebook.add(self.frame, text="Production")

        # ================= HEADER =================
        ttk.Label(self.frame, text="Production Date").grid(row=0, column=0, padx=10, pady=5)
        self.date_entry = DateEntry(self.frame, date_pattern="yyyy-mm-dd")
        self.date_entry.grid(row=0, column=1)

        ttk.Button(
            self.frame, text="Load Production",
            command=self.load_production
        ).grid(row=0, column=2, padx=10)

        # ================= PRODUCTION TABLE =================
        prod_cols = ("Cake", "Quantity (Kg)", "Source")
        self.prod_tree = ttk.Treeview(self.frame, columns=prod_cols, show="headings", height=10)
        for c in prod_cols:
            self.prod_tree.heading(c, text=c)
            self.prod_tree.column(c, width=160)

        self.prod_tree.grid(row=1, column=0, columnspan=3, padx=10, pady=10)

        # ================= SUMMARY TABLE =================
        sum_cols = ("Cake", "Total Qty (Kg)")
        self.sum_tree = ttk.Treeview(self.frame, columns=sum_cols, show="headings", height=6)
        for c in sum_cols:
            self.sum_tree.heading(c, text=c)
            self.sum_tree.column(c, width=200)

        self.sum_tree.grid(row=2, column=0, columnspan=3, padx=10, pady=10)

        # ================= INGREDIENT TABLE =================
        ing_cols = ("Ingredient", "Required", "Available", "Status")
        self.ing_tree = ttk.Treeview(self.frame, columns=ing_cols, show="headings", height=12)
        for c in ing_cols:
            self.ing_tree.heading(c, text=c)
            self.ing_tree.column(c, width=140)

        self.ing_tree.grid(row=1, column=3, rowspan=2, padx=10, pady=10)

        ttk.Button(
            self.frame, text="Check Ingredients",
            command=self.check_ingredients
        ).grid(row=3, column=0, pady=10)

        ttk.Button(
            self.frame, text="Reserve Ingredients",
            command=self.reserve_ingredients
        ).grid(row=3, column=1, pady=10)

        self.production = {}      # cake -> qty
        self.ingredients = {}     # ingredient -> total required

    # =====================================================
    def load_production(self):
        self.prod_tree.delete(*self.prod_tree.get_children())
        self.sum_tree.delete(*self.sum_tree.get_children())
        self.ing_tree.delete(*self.ing_tree.get_children())

        self.production = defaultdict(float)
        sel_date = self.date_entry.get()

        con = get_connection()
        cur = con.cursor()

        # -------- ORDERS --------
        cur.execute("""
            SELECT ct.TypeName, cv.VarietyName, oi.QuantityKg
            FROM Orders o
            JOIN OrderItems oi ON o.OrderID = oi.OrderID
            JOIN CakeVariety cv ON oi.VarietyID = cv.VarietyID
            JOIN CakeType ct ON cv.CakeTypeID = ct.CakeTypeID
            WHERE o.RequiredDate=%s
              AND o.Status IN ('CONFIRMED')
        """, (sel_date,))

        for t, v, q in cur.fetchall():
            cake = f"{t} - {v}"
            self.production[cake] += float(q)
            self.prod_tree.insert("", "end", values=(cake, q, "Order"))

        # -------- OUTLET REQUESTS --------
        cur.execute("""
            SELECT ct.TypeName, cv.VarietyName, cr.Qty
            FROM CakeRequest cr
            JOIN CakeVariety cv ON cr.VarietyID = cv.VarietyID
            JOIN CakeType ct ON cv.CakeTypeID = ct.CakeTypeID
            WHERE cr.RequiredDate=%s AND cr.Status='Requested'
        """, (sel_date,))

        for t, v, q in cur.fetchall():
            cake = f"{t} - {v}"
            self.production[cake] += float(q)
            self.prod_tree.insert("", "end", values=(cake, q, "Outlet"))

        con.close()

        # -------- SUMMARY --------
        for cake, qty in self.production.items():
            self.sum_tree.insert("", "end", values=(cake, f"{qty:.2f}"))

    # =====================================================
    def check_ingredients(self):
        self.ing_tree.delete(*self.ing_tree.get_children())
        self.ingredients = defaultdict(float)

        if not self.production:
            messagebox.showwarning("Warning", "Load production first")
            return

        con = get_connection()
        cur = con.cursor()

        # Aggregate ingredient requirements
        for cake, qty in self.production.items():
            variety = cake.split(" - ")[1]

            cur.execute("""
                SELECT i.IngredientName,
                       ri.QtyPerKg * %s AS required,
                       s.Quantity
                FROM CakeVariety cv
                JOIN Recipe r ON r.VarietyID = cv.VarietyID
                JOIN RecipeIngredient ri ON ri.RecipeID = r.RecipeID
                JOIN Ingredient i ON i.IngredientID = ri.IngredientID
                JOIN IngredientStock s ON s.IngredientID = i.IngredientID
                WHERE cv.VarietyName=%s
            """, (qty, variety))

            for ing, req, avail in cur.fetchall():
                self.ingredients[ing] += float(req)
                status = "OK" if avail >= req else f"Need {req-avail:.2f}"
                self.ing_tree.insert("", "end",
                    values=(ing, f"{req:.2f}", f"{avail:.2f}", status)
                )

        con.close()

    # =====================================================
    def reserve_ingredients(self):
        if not self.ingredients:
            messagebox.showwarning("Warning", "Check ingredients first")
            return

        con = get_connection()
        cur = con.cursor()

        for ing, req in self.ingredients.items():
            cur.execute("""
                UPDATE IngredientStock
                SET Quantity = Quantity - %s
                WHERE IngredientID = (
                    SELECT IngredientID FROM Ingredient WHERE IngredientName=%s
                )
            """, (req, ing))

        con.commit()
        con.close()

        messagebox.showinfo("Success", "Ingredients reserved successfully")
