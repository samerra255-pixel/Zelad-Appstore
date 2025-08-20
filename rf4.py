#pylint:disable=W0611
import tkinter as tk
from tkinter import messagebox, filedialog, colorchooser
import time, os, webbrowser

# ---------- پنجره حرفه‌ای ----------
def create_app_window(root, title="App", width=600, height=400):
    win = tk.Toplevel(root)
    win.geometry(f"{width}x{height}+100+100")
    win.configure(bg="#1e1e1e")
    win.overrideredirect(True)

    title_bar = tk.Frame(win, bg="#2c2c2c", height=30)
    title_bar.pack(fill="x")
    tk.Label(title_bar, text=title, bg="#2c2c2c", fg="white").pack(side="left", padx=10)

    def close(): win.destroy()
    def minimize(): win.withdraw()
    def toggle_maximize():
        win.state("zoomed" if win.state() == "normal" else "normal")

    for txt, cmd in [("🔲", minimize), ("🔳", toggle_maximize), ("❌", close)]:
        tk.Button(title_bar, text=txt, command=cmd, bg="#2c2c2c", fg="white", bd=0).pack(side="right", padx=5)

    def start_move(e): win.x = e.x; win.y = e.y
    def do_move(e): win.geometry(f"+{e.x_root - win.x}+{e.y_root - win.y}")
    title_bar.bind("<Button-1>", start_move)
    title_bar.bind("<B1-Motion>", do_move)

    content = tk.Frame(win, bg="#1e1e1e")
    content.pack(expand=True, fill="both")
    return win, content

# ---------- خوش‌آمدگویی ----------
def show_welcome(root):
    label = tk.Label(root, text="Welcome to Zelad OS 🖥️", fg="white", bg=root["bg"], font=("Arial", 18))
    label.pack(pady=20)
    root.after(3000, label.destroy)

# ---------- ساعت ----------
def update_clock(label):
    current_time = time.strftime("%H:%M:%S")
    label.config(text=current_time)
    label.after(1000, lambda: update_clock(label))

# ---------- تنظیمات ----------
def open_settings(root):
    win, content = create_app_window(root, "Settings ⚙️", 300, 300)

    def change_bg():
        color = colorchooser.askcolor()[1]
        if color:
            root.configure(bg=color)

    def resize(width, height):
        root.attributes("-fullscreen", False)
        root.geometry(f"{width}x{height}")

    def apply_custom():
        try:
            w = int(width_entry.get())
            h = int(height_entry.get())
            resize(w, h)
        except:
            messagebox.showerror("Error", "Invalid dimensions!")

    tk.Button(content, text="Change Desktop Color", command=change_bg, bg="#444", fg="white").pack(pady=5)

    tk.Label(content, text="Resize Desktop:", bg="#1e1e1e", fg="white").pack(pady=5)
    for w, h in [(800, 600), (1024, 768), (1280, 720)]:
        tk.Button(content, text=f"{w}x{h}", command=lambda w=w, h=h: resize(w, h), bg="#444", fg="white").pack(pady=2)

    width_entry = tk.Entry(content)
    height_entry = tk.Entry(content)
    width_entry.insert(0, "900")
    height_entry.insert(0, "600")
    width_entry.pack(pady=2)
    height_entry.pack(pady=2)
    tk.Button(content, text="Apply Custom Size", command=apply_custom, bg="#444", fg="white").pack(pady=5)
    # ---------- WordPad ----------
def open_wordpad(root):
    win, content = create_app_window(root, "WordPad 🧾", 600, 400)
    txt = tk.Text(content, bg="#252526", fg="white", insertbackground="white", font=("Consolas", 12))
    txt.pack(expand=True, fill="both", padx=10, pady=10)

    def save_file():
        file = filedialog.asksaveasfilename(defaultextension=".txt")
        if file:
            with open(file, "w", encoding="utf-8") as f:
                f.write(txt.get("1.0", "end"))

    def open_file():
        file = filedialog.askopenfilename()
        if file:
            with open(file, "r", encoding="utf-8") as f:
                txt.delete("1.0", "end")
                txt.insert("1.0", f.read())

    btns = tk.Frame(content, bg="#1e1e1e")
    btns.pack(fill="x", padx=10, pady=5)
    tk.Button(btns, text="📂 Open", command=open_file, bg="#444", fg="white").pack(side="left", padx=5)
    tk.Button(btns, text="💾 Save", command=save_file, bg="#444", fg="white").pack(side="left", padx=5)

def open_pes2017():
    try:
        pes_path = r"G:\game\pro evolution soccer 2017\pes2017.exe"
        os.startfile(pes_path)
    except Exception as e:
        messagebox.showerror("Error", f"❌ Couldn't launch PES 2017:\n{e}")

# ---------- مرورگر واقعی ----------
def open_browser(root):
    win, content = create_app_window(root, "Browser 🌐", 600, 500)
    url_entry = tk.Entry(content, bg="#333", fg="white", font=("Consolas", 12))
    url_entry.pack(fill="x", padx=10, pady=5)

    display = tk.Text(content, bg="#1e1e1e", fg="#ccc", font=("Consolas", 10), wrap="word")
    display.pack(expand=True, fill="both", padx=10, pady=5)

    def fetch():
        url = url_entry.get().strip()
        if not url.startswith("http"):
            url = "http://" + url
        try:
            import urllib.request
            html = urllib.request.urlopen(url).read().decode("utf-8")
            display.delete("1.0", "end")
            display.insert("1.0", html)
        except Exception as e:
            display.delete("1.0", "end")
            display.insert("1.0", f"❌ Error loading page:\n{e}")

    def open_external():
        webbrowser.open(url_entry.get())

    tk.Button(content, text="🔍 Go", command=fetch, bg="#444", fg="white").pack(pady=5)
    tk.Button(content, text="🌐 Open in Browser", command=open_external, bg="#444", fg="white").pack(pady=5)

def open_power_terminal(root):
    import os, datetime, winsound

    current_path = os.getcwd()

    win, content = create_app_window(root, "Power OS Terminal 💻", 900, 600)

    output = tk.Text(content, bg="#1e1e1e", fg="white", font=("Consolas", 12))
    output.pack(expand=True, fill="both")

    output.tag_config("logo", foreground="white")
    output.tag_config("user", foreground="cyan")
    output.tag_config("response", foreground="white")
    output.tag_config("error", foreground="red")

    input_frame = tk.Frame(content, bg="#1e1e1e")
    input_frame.pack(fill="x")

    path_label = tk.Label(input_frame, text=f"{current_path}///", fg="white", bg="#1e1e1e", font=("Consolas", 12))
    path_label.pack(side="left", padx=5)

    entry = tk.Entry(input_frame, bg="#2a2a2a", fg="white", insertbackground="white", font=("Consolas", 12))
    entry.pack(side="left", fill="x", expand=True)
    entry.focus()

    def get_time():
        return datetime.datetime.now().strftime("%H:%M:%S")

    def change_theme(color):
        themes = {
            "blue": {"bg": "#001f3f", "fg": "white", "entry": "#003366"},
            "red": {"bg": "#330000", "fg": "white", "entry": "#660000"},
            "green": {"bg": "#003300", "fg": "white", "entry": "#006600"},
            "default": {"bg": "#1e1e1e", "fg": "white", "entry": "#2a2a2a"},
            "gray": {"bg": "#3e3e3e", "fg": "white", "entry": "#1a1a1a"},
            "blue2": {"bg": "#003f4f", "fg": "white", "entry": "#006821"},
            "green2": {"bg": "#005500", "fg": "white", "entry": "#009900"},
        }
        if color in themes:
            theme = themes[color]
            output.config(bg=theme["bg"], fg=theme["fg"])
            entry.config(bg=theme["entry"], fg=theme["fg"], insertbackground=theme["fg"])
            path_label.config(bg=theme["bg"], fg=theme["fg"])
            input_frame.config(bg=theme["bg"])
            win.config(bg=theme["bg"])
            output.insert(tk.END, f"Theme changed to {color}\n", "response")
        else:
            output.insert(tk.END, f"Unknown color: {color}\n", "error")
            winsound.Beep(1000, 100)

    def show_logo():
        logo = """\
██████╗  ██████╗ ██╗    ██╗███████╗██████╗      ██████╗ ███████╗
██╔══██╗██╔═══██╗██║    ██║██╔════╝██╔══██╗    ██╔═══██╗██╔════╝
██████╔╝██║   ██║██║ █╗ ██║█████╗  ██████╔╝    ██║   ██║███████╗
██╔═══╝ ██║   ██║██║███╗██║██╔══╝  ██╔══██╗    ██║   ██║╚════██║
██║     ╚██████╔╝╚███╔███╔╝███████╗██║  ██║    ╚██████╔╝███████║
╚═╝      ╚═════╝  ╚══╝╚══╝ ╚══════╝╚═╝  ╚═╝     ╚═════╝ ╚══════╝
"""
        output.insert(tk.END, f"{logo}\n", "logo")

    def run_command(event=None):
        nonlocal current_path
        user_input = entry.get().strip()
        entry.delete(0, tk.END)

        if user_input == "":
            return

        output.insert(tk.END, f"\n{current_path}///{user_input}\n", "user")

        try:
            if user_input == "now":
                output.insert(tk.END, f"{datetime.datetime.now()}\n", "response")
            elif user_input == "clock":
                output.insert(tk.END, f"{get_time()}\n", "response")
            elif user_input == "info":
                output.insert(tk.END, "OSName=Power OS by DIGIFA\nVersion=alpha 0.2\nBuild=0002\nnumber:25p1\n", "response")
            elif user_input == "help":
                help_text = """Available Commands:
- now: Show date and time
- info: System info
- clock: Show current hour
- beep: Play test beep
- echo [text]: Print text
- dir: List directory contents
- clear / cls: Clear screen
- cd [path]: Change directory
- cc [color]: Change theme (default, blue, blue2, red, green,green2, gray)
- shutdown: Exit program
- help: Show this help
"""
                output.insert(tk.END, help_text, "response")
            elif user_input == "beep":
                winsound.Beep(1200, 150)
                output.insert(tk.END, "Beep sound played\n", "response")
            elif user_input.startswith("echo "):
                output.insert(tk.END, f"{user_input[5:]}\n", "response")
            elif user_input == "shutdown":
                win.destroy()
            elif user_input == "dir":
                items = "\n".join(os.listdir(current_path))
                output.insert(tk.END, f"{items}\n", "response")
            elif user_input in ["clear", "cls", "ca"]:
                output.delete("1.0", tk.END)
                show_logo()
            elif user_input.startswith("cd "):
                new_path = user_input[3:]
                try:
                    os.chdir(new_path)
                    current_path = os.getcwd()
                    path_label.config(text=f"{current_path}///")
                except FileNotFoundError:
                    output.insert(tk.END, "Unknown directory\n", "error")
                    winsound.Beep(1000, 100)
            elif user_input.startswith("cc "):
                color = user_input[3:].lower()
                change_theme(color)
            else:
                output.insert(tk.END, "Invalid command\n", "error")
                winsound.Beep(1000, 100)
        except Exception as e:
            output.insert(tk.END, f"Error: {str(e)}\n", "error")

    entry.bind("<Return>", run_command)
    show_logo()
    output.insert(tk.END, "Prowed by DIGIFA .Welcome. Type your command below.\n", "response")

# ---------- ماشین‌حساب ----------
def open_calculator(root):
    win, content = create_app_window(root, "Calculator 🧮", 300, 400)
    expression = ""
    equation = tk.StringVar()

    entry = tk.Entry(content, textvariable=equation, font=("Consolas", 20), bd=0, bg="#252526", fg="white", justify="right")
    entry.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

    btn_frame = tk.Frame(content, bg="#1e1e1e")
    btn_frame.pack(expand=True, fill="both")

    def press(num):
        nonlocal expression
        expression += str(num)
        equation.set(expression)

    def equalpress():
        nonlocal expression
        try:
            total = str(eval(expression))
            equation.set(total)
            expression = total
        except:
            equation.set("Error")
            expression = ""

    def clear():
        nonlocal expression
        expression = ""
        equation.set("")

    buttons = [
        ('7', '8', '9', '/'),
        ('4', '5', '6', '*'),
        ('1', '2', '3', '-'),
        ('0', '.', 'C', '+'),
        ('=',)
    ]

    for row in buttons:
        r = tk.Frame(btn_frame, bg="#1e1e1e")
        r.pack(expand=True, fill="both")
        for char in row:
            tk.Button(r, text=char, font=("Consolas", 18), fg="white", bg="#3c3c3c", bd=0,
                      command=lambda ch=char: press(ch) if ch not in ['C', '='] else (clear() if ch == 'C' else equalpress())
                      ).pack(side="left", expand=True, fill="both", padx=2, pady=2)

# ---------- چت‌بات ----------
def open_chatbot(root):
    win, content = create_app_window(root, "ChatBot 🤖", 600, 400)
    chat_box = tk.Text(content, bg="#1e1e1e", fg="white", font=("Consolas", 11), state="disabled", wrap="word")
    chat_box.pack(expand=True, fill="both", padx=10, pady=5)
    entry = tk.Entry(content, bg="#2c2c2c", fg="white", font=("Consolas", 11))
    entry.pack(fill="x", padx=10, pady=5)

    def respond():
        user_msg = entry.get().strip()
        if not user_msg: return
        entry.delete(0, "end")
        bot_msg = "🤖: سلام! چطور می‌تونم کمک کنم؟" if "سلام" in user_msg else "🤖: بگو ببینم چی تو ذهنته؟"
        chat_box.config(state="normal")
        chat_box.insert("end", f"🧑: {user_msg}\n{bot_msg}\n\n")
        chat_box.config(state="disabled")
        chat_box.see("end")

    entry.bind("<Return>", lambda e: respond())
   
    def open_image_viewer(root):
   
     from PIL import Image, ImageTk

    win, content = create_app_window(root, "Image Viewer 🖼️", 700, 500)

    canvas = tk.Canvas(content, bg="#1e1e1e")
    canvas.pack(expand=True, fill="both")

    def load_image():
        file = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif")])
        if file:
            try:
                img = Image.open(file)
                img = img.resize((600, 400), Image.ANTIALIAS)
                photo = ImageTk.PhotoImage(img)
                canvas.image = photo  # نگه‌داری مرجع
                canvas.delete("all")
                canvas.create_image(350, 250, image=photo)
            except Exception as e:
                messagebox.showerror("Error", f"❌ Couldn't open image:\n{e}")

    tk.Button(content, text="📂 Open Image", command=load_image, bg="#444", fg="white").pack(pady=5)
     
       # ---------- بازی کلیک ----------
def open_game1(root):
    win, content = create_app_window(root, "Click Game 🎮", 400, 400)
    score = tk.IntVar(value=0)
    label = tk.Label(content, text="Score: 0", font=("Arial", 14), bg="#1e1e1e", fg="white")
    label.pack()
    canvas = tk.Canvas(content, bg="white")
    canvas.pack(expand=True, fill="both")

    def spawn_box():
        canvas.delete("all")
        x = 50 + score.get()*5 % 300
        y = 50 + score.get()*3 % 300
        canvas.create_rectangle(x, y, x+50, y+50, fill="red", tags="box")

    def click(event):
        items = canvas.find_withtag("box")
        if items:
            canvas.delete("box")
            score.set(score.get() + 1)
            label.config(text=f"Score: {score.get()}")
            spawn_box()

    canvas.bind("<Button-1>", click)
    spawn_box()

# ---------- بازی اسپایدرمن ----------
def open_game2(root):
    win, content = create_app_window(root, "Spider-Man 🕷️", 500, 500)
    canvas = tk.Canvas(content, bg="black")
    canvas.pack(fill="both", expand=True)
    spidey = canvas.create_oval(50, 50, 90, 90, fill="red", tags="spidey")
    goal = canvas.create_rectangle(400, 400, 440, 440, fill="green")

    def move(dx, dy):
        canvas.move("spidey", dx, dy)
        x1, y1, x2, y2 = canvas.coords("spidey")
        gx1, gy1, gx2, gy2 = canvas.coords(goal)
        if x1 < gx2 and x2 > gx1 and y1 < gy2 and y2 > gy1:
            messagebox.showinfo("Victory!", "🕸️ Spider-Man reached the goal!")

    win.bind("<Up>", lambda e: move(0, -10))
    win.bind("<Down>", lambda e: move(0, 10))
    win.bind("<Left>", lambda e: move(-10, 0))
    win.bind("<Right>", lambda e: move(10, 0))

# ---------- تقویم ----------
def open_calendar(root):
    from datetime import datetime

    def gregorian_to_jalali(gy, gm, gd):
        g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
        if gy > 1600:
            jy = 979
            gy -= 1600
        else:
            jy = 0
            gy -= 621
        gy2 = gm > 2 and gy + 1 or gy
        days = 365 * gy + (gy2 + 3) // 4 - (gy2 + 99) // 100 + (gy2 + 399) // 400 - 80 + gd + g_d_m[gm - 1]
        jy += 33 * (days // 12053)
        days %= 12053
        jy += 4 * (days // 1461)
        days %= 1461
        if days > 365:
            jy += (days - 1) // 365
            days = (days - 1) % 365
        if days < 186:
            jm = 1 + days // 31
            jd = 1 + days % 31
        else:
            jm = 7 + (days - 186) // 30
            jd = 1 + (days - 186) % 30
        return jy, jm, jd

    win, content = create_app_window(root, "Calendar 📅", 300, 250)
    today = datetime.today()
    gy, gm, gd = today.year, today.month, today.day
    jy, jm, jd = gregorian_to_jalali(gy, gm, gd)

    tk.Label(content, text=f"Gregorian: {gy}-{gm:02}-{gd:02}", bg="#1e1e1e", fg="#ccc").pack(pady=5)
    tk.Label(content, text=f"Jalali: {jy}/{jm:02}/{jd:02}", bg="#1e1e1e", fg="#ccc").pack()

# ---------- فایل‌گردان ----------
def open_explorer(root):
    import platform
    import string

    win, content = create_app_window(root, "File Explorer 📁", 700, 500)

    left = tk.Frame(content, bg="#1e1e1e", width=200)
    left.pack(side="left", fill="y")

    right = tk.Frame(content, bg="#252526")
    right.pack(side="right", expand=True, fill="both")

    drive_list = tk.Listbox(left, bg="#2c2c2c", fg="white", font=("Consolas", 11))
    drive_list.pack(fill="y", expand=True, padx=5, pady=5)

    file_list = tk.Listbox(right, bg="#1e1e1e", fg="white", font=("Consolas", 11))
    file_list.pack(fill="both", expand=True, padx=5, pady=5)

    def list_drives():
        drives = []
        if platform.system() == "Windows":
            for letter in string.ascii_uppercase:
                path = f"{letter}:\\"
                if os.path.exists(path):
                    drives.append(path)
        else:
            drives = ["/"]
        for d in drives:
            drive_list.insert(tk.END, d)

    def list_files(event=None):
        file_list.delete(0, tk.END)
        selected_drive = drive_list.get(tk.ACTIVE)
        try:
            items = os.listdir(selected_drive)
            for item in items:
                file_list.insert(tk.END, item)
        except Exception as e:
            file_list.insert(tk.END, f"❌ Error: {e}")

    def open_file(event=None):
        selected_drive = drive_list.get(tk.ACTIVE)
        selected_file = file_list.get(tk.ACTIVE)
        path = os.path.join(selected_drive, selected_file)
        if os.path.isfile(path):
            webbrowser.open(path)

    drive_list.bind("<<ListboxSelect>>", list_files)
    file_list.bind("<Double-Button-1>", open_file)

    list_drives()
    
def open_python_writer(root):
    import subprocess

    win, content = create_app_window(root, "Python Writer 🐍", 700, 500)

    # ---------- ویرایشگر کد ----------
    editor = tk.Text(content, bg="#1e1e1e", fg="white", insertbackground="white", font=("Consolas", 12))
    editor.pack(expand=True, fill="both", padx=10, pady=5)

    # ---------- خروجی ----------
    output = tk.Text(content, bg="#2c2c2c", fg="#00ff00", font=("Consolas", 11), height=10, state="disabled")
    output.pack(fill="x", padx=10, pady=5)

    def write_output(text):
        output.config(state="normal")
        output.delete("1.0", "end")
        output.insert("end", text)
        output.config(state="disabled")

    def run_code():
        code = editor.get("1.0", "end")
        with open("temp_code.py", "w", encoding="utf-8") as f:
            f.write(code)
        try:
            result = subprocess.run(["python", "temp_code.py"], capture_output=True, text=True, timeout=5)
            output_text = result.stdout + result.stderr
        except Exception as e:
            output_text = f"❌ Error: {e}"
        write_output(output_text)

    def save_code():
        file = filedialog.asksaveasfilename(defaultextension=".py")
        if file:
            with open(file, "w", encoding="utf-8") as f:
                f.write(editor.get("1.0", "end"))

    def open_code():
        file = filedialog.askopenfilename(filetypes=[("Python Files", "*.py")])
        if file:
            with open(file, "r", encoding="utf-8") as f:
                editor.delete("1.0", "end")
                editor.insert("1.0", f.read())

    # ---------- دکمه‌ها ----------
    btns = tk.Frame(content, bg="#1e1e1e")
    btns.pack(fill="x", padx=10, pady=5)

    tk.Button(btns, text="📂 Open", command=open_code, bg="#444", fg="white").pack(side="left", padx=5)
    tk.Button(btns, text="💾 Save", command=save_code, bg="#444", fg="white").pack(side="left", padx=5)
    tk.Button(btns, text="▶️ Run", command=run_code, bg="#0078D7", fg="white").pack(side="right", padx=5)

# ---------- مدیا پلیر ----------
def open_media_player(root):
    try:
        import pygame
        pygame.mixer.init()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to initialize audio:\n{e}")
        return

    win, content = create_app_window(root, "Media Player 🎶", 400, 200)

    def load_file():
        file = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
        if file:
            try:
                pygame.mixer.music.load(file)
                pygame.mixer.music.play()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to play file:\n{e}")

    def pause():
        try: pygame.mixer.music.pause()
        except: pass

    def resume():
        try: pygame.mixer.music.unpause()
        except: pass

    def stop():
        try: pygame.mixer.music.stop()
        except: pass

    for txt, cmd in [("🎵 Load & Play", load_file), ("⏸️ Pause", pause), ("▶️ Resume", resume), ("⏹️ Stop", stop)]:
        tk.Button(content, text=txt, command=cmd, bg="#444", fg="white").pack(pady=5)

# ---------- لیست اپ‌ها ----------
def get_all_apps(root):
    return [
    ("⚽", "PES 2017", lambda: 
    open_pes2017()),
    ("🖼️", "Image Viewer", lambda: open_image_viewer(root)),
    ("🐍", "Python Writer", lambda: open_python_writer(root)),
    ("💻", "Power Terminal", lambda: open_power_terminal(root)),
        ("🧾", "WordPad", lambda: open_wordpad(root)),
        ("🌐", "Browser", lambda: open_browser(root)),
        ("🧮", "Calculator", lambda: open_calculator(root)),
        ("🤖", "ChatBot", lambda: open_chatbot(root)),
        ("🎮", "Click Game", lambda: open_game1(root)),
        ("🕷️", "Spider-Man", lambda: open_game2(root)),
        ("📅", "Calendar", lambda: open_calendar(root)),
        ("📁", "Explorer", lambda: open_explorer(root)),
        ("🎶", "Media Player", lambda: open_media_player(root)),
        ("⚙️", "Settings", lambda: open_settings(root)),
        ("📴", "Shutdown", lambda: shutdown_sequence(root))
    ]

# ---------- منوی Start ----------
def build_start_menu(root):
    menu = tk.Frame(root, bg="#1f1f1f", width=300, height=400, bd=2, relief="ridge")
    menu.place_forget()
    visible = [False]

    def toggle():
        if visible[0]:
            menu.place_forget()
            visible[0] = False
        else:
            x = 10
            y = root.winfo_height() - 450
            menu.place(x=x, y=y)
            visible[0] = True

    grid = tk.Frame(menu, bg="#1f1f1f")
    grid.pack(padx=10, pady=10)

    for i, (icon, name, cmd) in enumerate(get_all_apps(root)):
        card = tk.Frame(grid, bg="#2a2a2a", width=120, height=50)
        card.grid(row=i, column=0, pady=5)
        card.grid_propagate(False)
        tk.Button(card, text=f"{icon} {name}", command=cmd, bg="#2a2a2a", fg="white", bd=0, anchor="w").pack(fill="both")

    return toggle

# ---------- تسک‌بار ----------
def create_taskbar(root, toggle_start):
    bar = tk.Frame(root, bg="#333", height=40)
    bar.pack(side="bottom", fill="x")
    tk.Button(bar, text="🪟", command=toggle_start, bg="#333", fg="white", bd=0, font=("Segoe UI", 12)).pack(side="left", padx=10)

    favorites = [
        ("🧾", lambda: open_wordpad(root)),
        ("🌐", lambda: open_browser(root)),
        ("🧮", lambda: open_calculator(root)),
        ("🤖", lambda: open_chatbot(root))
    ]
    center = tk.Frame(bar, bg="#333")
    center.place(relx=0.5, rely=0.5, anchor="center")
    for icon, cmd in favorites:
        tk.Button(center, text=icon, command=cmd, bg="#333", fg="white", bd=0, font=("Segoe UI", 14)).pack(side="left", padx=10)

    clock = tk.Label(bar, fg="white", bg="#333", font=("Arial", 12))
    clock.pack(side="right", padx=10)
    update_clock(clock)

# ---------- شورتکات‌ها ----------
def create_shortcuts(root):
    shortcuts = [
        ("🧾", lambda: open_wordpad(root), 50, 100),
        ("🌐", lambda: open_browser(root), 150, 100),
        ("🎶", lambda: open_media_player(root), 250, 100),
        ("🕷️", lambda: open_game2(root), 350, 100)
    ]
    for icon, cmd, x, y in shortcuts:
        btn = tk.Button(root, text=icon, command=cmd, font=("Arial", 14), bg="#444", fg="white", width=4, height=2)
        btn.place(x=x, y=y)

# ---------- خاموشی ----------
def shutdown_sequence(root):
    for widget in root.winfo_children():
        widget.destroy()
    msg = tk.Label(root, text="Shutting down...", fg="white", bg="blue", font=("Arial", 24))
    msg.pack(expand=True)
    root.update()
    time.sleep(2)
    root.destroy()

# ---------- ورود ----------
def show_login(callback):
    login = tk.Tk()
    login.title("Welcome to Zelad OS")
    login.attributes("-fullscreen", True)
    login.configure(bg="#1e1e1e")

    # ---------- کانتینر مرکزی ----------
    container = tk.Frame(login, bg="#1e1e1e")
    container.place(relx=0.5, rely=0.5, anchor="center")

    # ---------- تصویر کاربر ----------
    avatar = tk.Canvas(container, width=100, height=100, bg="#1e1e1e", highlightthickness=0)
    avatar.create_oval(10, 10, 90, 90, fill="#444")
    avatar.create_text(50, 50, text="👤", font=("Arial", 32), fill="white")
    avatar.pack(pady=30)

    # ---------- نام کاربری ----------
    username = tk.Label(container, text="zelad", font=("Segoe UI", 18), fg="white", bg="#1e1e1e")
    username.pack(pady=5)

    # ---------- فیلد رمز عبور ----------
    tk.Label(container, text="Enter password", fg="#aaa", bg="#1e1e1e").pack(pady=10)
    entry = tk.Entry(container, show="*", font=("Segoe UI", 14), width=25, bg="#2c2c2c", fg="white", insertbackground="white")
    entry.pack(pady=5)

    # ---------- پیام خطا ----------
    error_label = tk.Label(container, text="", fg="red", bg="#1e1e1e", font=("Segoe UI", 10))
    error_label.pack()

    # ---------- دکمه ورود ----------
    def check():
        if entry.get() == "7525":
            animate_exit()
        else:
            error_label.config(text="❌ Incorrect password")

    btn = tk.Button(container, text="Sign in", command=check, font=("Segoe UI", 12), bg="#0078D7", fg="white", width=15)
    btn.pack(pady=20)

    # ---------- انیمیشن ورود ----------
    def fade_in(widget, step=0):
        alpha = step / 10
        login.attributes("-alpha", alpha)
        if step < 10:
            login.after(50, lambda: fade_in(widget, step + 1))

    fade_in(login)

    # ---------- انیمیشن خروج ----------
    def animate_exit(step=10):
        alpha = step / 10
        login.attributes("-alpha", alpha)
        if step > 0:
            login.after(50, lambda: animate_exit(step - 1))
        else:
            login.destroy()
            callback()

    login.mainloop()

# ---------- اجرای Zelad OS ----------
def launch_desktop():
    root = tk.Tk()
    root.title("Zelad OS - Signature Edition")
    root.attributes("-fullscreen", True)
    root.configure(bg="#222")
    show_welcome(root)
    create_shortcuts(root)
    toggle_start = build_start_menu(root)
    create_taskbar(root, toggle_start)
    root.mainloop()

# ---------- شروع برنامه ----------
show_login(launch_desktop)