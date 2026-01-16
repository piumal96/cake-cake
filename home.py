import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

import management

# ---------------- Button Actions ----------------
def open_order():
    import order
    order.launch()

def open_outlet_sale():
    import outlet_sale
    outlet_sale.launch()


def open_management():
    import management
    management.launch()


def open_reports():
    import report
    report.launch()



# ---------------- Main Window ----------------
def launch():
    root = tk.Tk()
    root.title("Cake & Cake | Management System")
    root.geometry("750x550")
    root.resizable(False, False)

    # ---------------- Header ----------------
    header = tk.Frame(root)
    header.pack(pady=15)

    # Load Logo
    try:
        logo_img = Image.open("logo.jpeg")
        logo_img = logo_img.resize((100, 100))
        logo = ImageTk.PhotoImage(logo_img)
        logo_label = tk.Label(header, image=logo)
        logo_label.pack()
    except Exception:
        pass

    tk.Label(
        header,
        text="Cake & Cake",
        font=("Segoe Script", 26, "bold")
    ).pack(pady=(5, 0))

    tk.Label(
        header,
        text="Cake Outlet Management System",
        font=("Segoe UI", 11)
    ).pack()

    # ---------------- Dashboard Area ----------------
    content = tk.Frame(root)
    content.pack(expand=True, pady=20)

    def dashboard_button(text, command):
        return tk.Button(
            content,
            text=text,
            command=command,
            font=("Segoe UI", 12, "bold"),
            width=26,
            height=3,
            cursor="hand2"
        )

    # dashboard_button("Order Cake", open_order, "#e84393").grid(row=0, column=0, padx=20, pady=15, lambda: open_order())
    btn_order = dashboard_button(
        "🧁 Order Cake",
        open_order
    )
    btn_order.grid(row=0, column=0, padx=20, pady=15)

    btn_outlet = dashboard_button(
        "🧾 Outlet Sale",
        open_outlet_sale
    )
    btn_outlet.grid(row=0, column=1, padx=20, pady=15)


    btn_manage = dashboard_button(
        "🧁 Cake & Ingredient\nManagement",
        open_management
    )
    btn_manage.grid(row=1, column=0, padx=20, pady=15)

    dashboard_button("📊 Reports", open_reports).grid(row=1, column=1, padx=20, pady=15)

    # ---------------- Footer ----------------
    footer = tk.Frame(root, height=40)
    footer.pack(fill="x")

    tk.Label(
        footer,
        text="© 2026 Cake & Cake | Baking is My Therapy",
        font=("Segoe UI", 9)
    ).pack(pady=10)


    root.mainloop()

if __name__ == "__main__":
    launch()
