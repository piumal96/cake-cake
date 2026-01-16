# report.py
# Cake & Cake – Reporting Module
# Fully matched to current database schema

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from db import get_connection


# ---------------- COMMON HELPERS ----------------
def clear_tree(tree):
    for i in tree.get_children():
        tree.delete(i)


def setup_tree(tree, cols, widths=None):
    tree["columns"] = cols
    tree["show"] = "headings"
    for i, c in enumerate(cols):
        tree.heading(c, text=c)
        w = widths[i] if widths else 140
        tree.column(c, width=w, anchor="w")


def fetch_all(sql, params=()):
    con = get_connection()
    cur = con.cursor()
    cur.execute(sql, params)
    rows = cur.fetchall()
    con.close()
    return rows


# ---------------- MAIN UI ----------------
def launch(parent=None):
    win = tk.Toplevel(parent) if parent else tk.Tk()
    win.title("Reports | Cake & Cake")
    win.geometry("1100x650")

    ttk.Label(win, text="📊 Reports", font=("Segoe UI", 20, "bold")).pack(pady=10)

    notebook = ttk.Notebook(win)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    # =====================================================
    # TAB 1 – DAILY INCOME
    # =====================================================
    from datetime import date
    from tkcalendar import DateEntry

    tab_daily = ttk.Frame(notebook)
    notebook.add(tab_daily, text="Daily Income")

    top = ttk.Frame(tab_daily)
    top.pack(fill="x", pady=5, padx=10)

    # -------- Date selector --------
    ttk.Label(top, text="Date:").pack(side="left")

    day_picker = DateEntry(
        top,
        width=12,
        date_pattern="yyyy-mm-dd",
        maxdate=date.today()
    )
    day_picker.pack(side="left", padx=5)

    # -------- Total label --------
    total_lbl = ttk.Label(
        top,
        text="Total: Rs. 0.00",
        font=("Segoe UI", 11, "bold")
    )
    total_lbl.pack(side="right")

    # -------- Table --------
    tree = ttk.Treeview(tab_daily, height=18)
    setup_tree(
        tree,
        ("Source", "Count", "Amount"),
        (200, 120, 160)
    )
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    # -------- Load function --------
    def load_daily():
        clear_tree(tree)

        d = day_picker.get_date().strftime("%Y-%m-%d")
        total = 0.0

        # Orders income
        rows = fetch_all(
            """
            SELECT COUNT(*), COALESCE(SUM(TotalAmount), 0)
            FROM Orders
            WHERE OrderDate = %s
            """,
            (d,)
        )
        tree.insert("", "end",
            values=("Orders", rows[0][0], f"{rows[0][1]:.2f}")
        )
        total += float(rows[0][1])

        # Outlet sales income
        rows = fetch_all(
            """
            SELECT COUNT(*), COALESCE(SUM(TotalAmount), 0)
            FROM OutletSale
            WHERE SaleDate = %s
            """,
            (d,)
        )
        tree.insert("", "end",
            values=("Outlet Sales", rows[0][0], f"{rows[0][1]:.2f}")
        )
        total += float(rows[0][1])

        total_lbl.config(text=f"Total: Rs. {total:.2f}")

    # -------- Generate button --------
    ttk.Button(top, text="Generate", command=load_daily)\
        .pack(side="left", padx=8)


    # =====================================================
    # TAB 2 – MONTHLY INCOME
    # =====================================================
    # ---------------- Monthly Income ----------------
    tab_month = ttk.Frame(notebook)
    notebook.add(tab_month, text="Monthly Income")

    top = ttk.Frame(tab_month)
    top.pack(fill="x", pady=8, padx=10)

    ttk.Label(top, text="Select Month:").pack(side="left")

    month_picker = DateEntry(
        top,
        date_pattern="yyyy-mm-dd",
        width=12
    )
    month_picker.set_date(date.today())
    month_picker.pack(side="left", padx=6)

    total_lbl_m = ttk.Label(
        top,
        text="Total: Rs. 0.00",
        font=("Segoe UI", 11, "bold")
    )
    total_lbl_m.pack(side="right")

    tree_m = ttk.Treeview(tab_month, height=18)
    setup_tree(tree_m, ("Source", "Amount"), (300, 200))
    tree_m.pack(fill="both", expand=True, padx=10, pady=10)

    def load_month():
        clear_tree(tree_m)

        selected = month_picker.get_date()
        ym = selected.strftime("%Y-%m")
        total = 0.0

        # Orders
        r1 = fetch_all(
            "SELECT COALESCE(SUM(TotalAmount),0) "
            "FROM Orders WHERE DATE_FORMAT(OrderDate,'%Y-%m')=%s",
            (ym,)
        )
        tree_m.insert("", "end",
            values=("Orders", f"{r1[0][0]:.2f}")
        )
        total += float(r1[0][0])

        # Outlet Sales
        r2 = fetch_all(
            "SELECT COALESCE(SUM(TotalAmount),0) "
            "FROM OutletSale WHERE DATE_FORMAT(SaleDate,'%Y-%m')=%s",
            (ym,)
        )
        tree_m.insert("", "end",
            values=("Outlet Sales", f"{r2[0][0]:.2f}")
        )
        total += float(r2[0][0])

        total_lbl_m.config(text=f"Total: Rs. {total:.2f}")

    ttk.Button(top, text="Generate", command=load_month)\
        .pack(side="left", padx=10)



    # =====================================================
    # TAB 3 – CAKE-WISE SALES
    # =====================================================
    tab_cake = ttk.Frame(notebook)
    notebook.add(tab_cake, text="Cake-wise Sales")

    tree_c = ttk.Treeview(tab_cake, height=20)
    setup_tree(tree_c, ("Cake", "Total Qty", "Revenue"), (350, 120, 160))
    tree_c.pack(fill="both", expand=True)

    def load_cakes():
        clear_tree(tree_c)

        sql = """
        SELECT CONCAT(ct.TypeName,' - ',cv.VarietyName) AS cake,
               SUM(x.qty), SUM(x.total)
        FROM (
            SELECT oi.VarietyID, oi.QuantityKg AS qty, oi.LineTotal AS total
            FROM OrderItems oi
            UNION ALL
            SELECT sd.VarietyID, sd.Quantity, sd.Subtotal
            FROM OutletSaleDetail sd
        ) x
        JOIN CakeVariety cv ON x.VarietyID=cv.VarietyID
        JOIN CakeType ct ON cv.CakeTypeID=ct.CakeTypeID
        GROUP BY cake
        ORDER BY SUM(x.qty) DESC
        """
        for r in fetch_all(sql):
            tree_c.insert("", "end", values=(r[0], r[1], f"{r[2]:.2f}"))

    ttk.Button(tab_cake, text="Refresh", command=load_cakes).pack(pady=5)

    # =====================================================
    # TAB 4 – CUSTOMER REPORT
    # =====================================================
    tab_cust = ttk.Frame(notebook)
    notebook.add(tab_cust, text="Customer Report")

    tree_u = ttk.Treeview(tab_cust, height=20)
    setup_tree(tree_u, ("Customer", "Orders", "Spent"), (300, 120, 160))
    tree_u.pack(fill="both", expand=True)

    def load_customers():
        clear_tree(tree_u)
        sql = """
        SELECT c.Name,
               COUNT(o.OrderID),
               COALESCE(SUM(o.TotalAmount),0)
        FROM Customer c
        LEFT JOIN Orders o ON o.CustomerID=c.CustomerID
        GROUP BY c.CustomerID
        """
        for r in fetch_all(sql):
            tree_u.insert("", "end", values=(r[0], r[1], f"{r[2]:.2f}"))

    ttk.Button(tab_cust, text="Refresh", command=load_customers).pack(pady=5)

    # =====================================================
    # TAB 5 – ORDER & OUTLET SUMMARY
    # =====================================================
    tab_sum = ttk.Frame(notebook)
    notebook.add(tab_sum, text="Order Summary")

    tree_s = ttk.Treeview(tab_sum, height=20)
    setup_tree(tree_s, ("Type", "ID", "Date", "Amount", "Status"), (120, 80, 120, 140, 120))
    tree_s.pack(fill="both", expand=True)

    def load_summary():
        clear_tree(tree_s)

        sql1 = """
        SELECT 'Order', OrderID, OrderDate, TotalAmount, Status FROM Orders
        """
        for r in fetch_all(sql1):
            tree_s.insert("", "end", values=r)

        sql2 = """
        SELECT 'Outlet', SaleID, SaleDate, TotalAmount, 'Completed' FROM OutletSale
        """
        for r in fetch_all(sql2):
            tree_s.insert("", "end", values=r)

    ttk.Button(tab_sum, text="Refresh", command=load_summary).pack(pady=5)

    return win


if __name__ == "__main__":
    launch()
    tk.mainloop()
