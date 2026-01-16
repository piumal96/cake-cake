import tkinter as tk
from PIL import Image, ImageTk
from config import BG_COLOR_DARK, PINK_ACCENT, FONT_SPLASH, FONT_SPLASH_SUB, LOGO_PATH


def open_home():
    splash.destroy()
    import home
    home.launch()

splash = tk.Tk()
splash.title("Cake & Cake")
splash.geometry("600x400")
splash.configure(bg=BG_COLOR_DARK)
splash.overrideredirect(True)

# Center window
x = (splash.winfo_screenwidth() // 2) - 300
y = (splash.winfo_screenheight() // 2) - 200
splash.geometry(f"+{x}+{y}")

# Logo
img = Image.open(LOGO_PATH)
img = img.resize((220, 220))
logo = ImageTk.PhotoImage(img)

tk.Label(splash, image=logo, bg=BG_COLOR_DARK).pack(pady=30)
tk.Label(
    splash,
    text="Cake & Cake",
    fg=PINK_ACCENT,
    bg=BG_COLOR_DARK,
    font=FONT_SPLASH
).pack()

tk.Label(
    splash,
    text="Baking is My Therapy",
    fg="white",
    bg=BG_COLOR_DARK,
    font=FONT_SPLASH_SUB
).pack(pady=10)

splash.after(3000, open_home)
splash.mainloop()
