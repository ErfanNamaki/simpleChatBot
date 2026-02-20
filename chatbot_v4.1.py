import tkinter as tk
from tkinter import Button, messagebox, colorchooser, font, filedialog, simpledialog
import re
import random
from datetime import datetime
import requests
import webbrowser
import os
import sympy as sp

# بررسی و ایجاد فایل users.txt
if not os.path.exists("users.txt"):
    with open("users.txt", "w") as file:
        file.write("")

print("شروع برنامه...")  # پیام دیباگ

# متغیرهای جهانی
games = ["سنگ کاغذ قیچی", "حدس سن"]
inappropriate_content = ["توهین", "ناسزا", "فحش", "خر", "پوفیوز", "الفاض بد"]
weather_api_url = "http://localhost:5000/weather"  # آدرس API هواشناسی
knowledge_base = {
    "سلام": "سلام، چطور می‌توانم کمک کنم؟",
    "چطوری": "من خوبم، ممنون! چطور می‌توانم به شما کمک کنم؟",
    "سفر": "سفر یکی از بهترین تجربیات زندگی است. شما قصد دارید به کجا سفر کنید؟",
    "مازندران": "چه جای خوبی انتخاب کردی خوش آب و هوا و سرسبز با کلی مکان های دیدنی مثل: آب پری، پارک جنگلی نور، کوه‌دیر، دین کوه سی سنگان وجود دارد",
    "ورزش": "من علاقه زیادی به ورزش دارم! شما در مورد چه ورزشی می‌خواهید بدانید؟",
    "فوتبال": "بازی جالبیه خب چه تیمی رو دوست داری؟",
    "پرسپولیس": "خیلی ضعیفین کلی گل قراره از استقلال بخورین به قول ادما سوراخ سوراخش میکنیم",
    "استقلال": "عه چه جالب منم استقلال رو دوست دارم چیه این پرسپولیس",
    "بسکتبال": "بسکتبال بازی جذابیه. تو بسکتبال دو تیم 5 نفره باید تلاش کنند تا توپ را وارد حلقه تور کنند تا امتیاز بگیرند.",
    "والیبال": "والیبال یکی از ورزش‌های تیمی محبوب است که در آن دو تیم شش نفره سعی می‌کنند توپ را بر فراز تور به زمین حریف بفرستند تا امتیاز کسب کنند",
    "تنیس": "تنیس یک ورزش راکتی است که می‌تواند به صورت انفرادی یا دوبل بازی شود. بازیکنان باید توپ را به نحوی بزنند که حریف نتواند آن را در زمین خود بازگرداند.",
    "شنا": "شنا یکی از بهترین ورزش‌ها برای سلامتی کل بدن است و می‌تواند به صورت تفریحی یا رقابتی انجام شود",
    "دو و میدانی": "دو و میدانی شامل مجموعه‌ای از رشته‌های ورزشی مانند دو سرعت، دو استقامت، پرش طول، و پرتاب وزنه است",
    "اسکی": "اسکی یکی از ورزش‌های زمستانی است که در آن افراد با استفاده از تجهیزات مخصوص بر روی برف سر می‌خورند",
    "اسکواش": "اسکواش یک ورزش راکتی است که در یک زمین بسته با دیوارهایی که توپ باید به آن‌ها برخورد کند، انجام می‌شود",
    "کوهنوردی": "کوهنوردی فعالیتی است که در آن افراد به صعود از کوه‌ها می‌پردازند و می‌تواند هم به صورت تفریحی و هم به صورت ورزشی انجام شود.",
    "قایقرانی": "قایقرانی ورزشی آبی است که در آن افراد با استفاده از قایق‌های مختلف در آب‌های آرام یا خروشان رانندگی می‌کنند",
}

current_font = ("Arial", 12)
font_color = "black"
last_command = ""

def open_login():
    global root_login, entry_name, entry_password
    root_login = tk.Tk()
    root_login.title("صفحه ورود")
    frame_login = tk.Frame(root_login)
    label_name = tk.Label(frame_login, text="یوزرنیم : ")
    label_password = tk.Label(frame_login, text="رمز : ")
    entry_name = tk.Entry(frame_login, width=30)
    entry_password = tk.Entry(frame_login, show="*", width=30)
    entry_password.bind("<Return>", lambda event: login())
    label_name.pack()
    entry_name.pack()
    label_password.pack()
    entry_password.pack()
    button_login = tk.Button(frame_login, text="ورود", command=login, width=25)
    button_register_page = tk.Button(frame_login, text="ثبت نام", command=open_registration, width=25)
    button_login.pack()
    button_register_page.pack()
    frame_login.pack()
    print("صفحه ورود باز شد...")  # پیام دیباگ
    root_login.mainloop()

def login():
    name = entry_name.get()
    password = entry_password.get()
    with open("users.txt", "r") as file:
        users = file.readlines()
    for user in users:
        user_name, user_email, user_password = user.strip().split(",")
        if name == user_name and password == user_password:
            root_login.destroy()
            print("ورود موفق...")  # پیام دیباگ
            open_chatbot(name)
            return
    messagebox.showerror("Error", "نام کاربری یا رمز عبور نادرست است")
    print("ورود ناموفق...")  # پیام دیباگ

def open_registration():
    global root_registration, entry_name_reg, entry_email_reg, entry_password_reg
    root_login.destroy()
    root_registration = tk.Tk()
    root_registration.title("صفحه ثبت نام")
    frame_registration = tk.Frame(root_registration)
    label_name = tk.Label(frame_registration, text="یوزرنیم : ")
    label_email = tk.Label(frame_registration, text="ایمیل : ")
    label_password = tk.Label(frame_registration, text="رمز : ")
    entry_name_reg = tk.Entry(frame_registration, width=30)
    entry_email_reg = tk.Entry(frame_registration, width=30)
    entry_password_reg = tk.Entry(frame_registration, show="*", width=30)
    entry_password_reg.bind("<Return>", lambda event: register())
    label_name.pack()
    entry_name_reg.pack()
    label_email.pack()
    entry_email_reg.pack()
    label_password.pack()
    entry_password_reg.pack()
    button_register = tk.Button(frame_registration, text="ثبت نام", command=register, width=25)
    button_login_page = tk.Button(frame_registration, text="صفحه ورود", command=open_login, width=25)
    button_register.pack()
    button_login_page.pack()
    frame_registration.pack()
    print("صفحه ثبت نام باز شد...")  # پیام دیباگ
    root_registration.mainloop()

def register():
    name = entry_name_reg.get()
    email = entry_email_reg.get()
    password = entry_password_reg.get()
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        messagebox.showerror("Error", "آدرس ایمیل نامعتر است")
        return
    with open("users.txt", "r") as file:
        users = file.readlines()
        for user in users:
            user_name, user_email, user_password = user.strip().split(",")
            if name == user_name:
                messagebox.showerror("Error", "نام کاربری موجود است")
                return
    with open("users.txt", "a") as file:
        file.write(f"{name},{email},{password}\n")
    messagebox.showinfo("ثبت نام", "ثبت نام با موفقیت انجام شد!")
    root_registration.destroy()
    open_login()
    print("ثبت نام موفق...")  # پیام دیباگ

def get_weather(city):
    try:
        response = requests.get(f"{weather_api_url}?city={city}")
        data = response.json()
        if "error" in data:
            return "مشکلی در دریافت اطلاعات هواشناسی رخ داد."
        return f"آب و هوای {data['city']}: {data['description']} با دمای {data['temperature']} درجه سانتی‌گراد."
    except Exception as e:
        return f"خطا در اتصال به سرور هواشناسی. {e}"

def ask_for_location():
    city = simpledialog.askstring("ورود", "لطفا مکان مورد نظر را وارد کنید:")
    if city:
        return get_weather(city)
    return "مکان وارد نشد."

def unknown_command(msg):
    result = messagebox.askquestion("جستجو", "متاسفانه داده‌ای درباره دستور ورودی تو دیتابیس یافت نشد. می‌خواهید برایتان جستجو کنم؟")
    if result == 'yes':
        webbrowser.open(f"https://www.google.com/search?q={msg}")

def check_for_inappropriate_content(msg):
    return any(word in msg for word in inappropriate_content)

def rock_paper_scissors():
    options = ["سنگ", "کاغذ", "قیچی"]
    return random.choice(options)

def guess_age():
    return random.randint(1, 100)

def play_game(game_name):
    if game_name == "سنگ کاغذ قیچی":
        return rock_paper_scissors()
    elif game_name == "حدس سن":
        return guess_age()

def open_font_window():
    global font_window
    font_window = tk.Toplevel(root_chatbot)
    font_var = tk.StringVar(font_window)
    font_optionmenu = tk.OptionMenu(font_window, font_var, *font.families())
    font_optionmenu.pack()
    size_var = tk.StringVar(font_window)
    size_optionmenu = tk.OptionMenu(font_window, size_var, *range(8, 30))
    size_optionmenu.pack()
    font_button = tk.Button(font_window, text="OK", command=lambda: set_font(font_var, size_var), width=8)
    font_button.pack()

def set_font(font_var, size_var):
    global current_font
    new_font = font_var.get()
    new_size = int(size_var.get())
    current_font = (new_font, new_size)
    msg_list.tag_configure("right", justify="right")
    msg_list.config(font=current_font)
    font_window.destroy()

def open_settings():
    settings_window = tk.Toplevel(root_chatbot)
    button_font = tk.Button(settings_window, text="تغیر فونت", command=open_font_window, width=18)
    button_color = tk.Button(settings_window, text="تغیر رنگ", command=change_color, width=18)
    button_dark_theme = tk.Button(settings_window, text="تم دارک", command=apply_dark_theme, width=18)
    button_light_theme = tk.Button(settings_window, text="تم لایت", command=apply_light_theme, width=18)
    button_logout = tk.Button(settings_window, text="خروج از حساب", command=logout, width=18)
    button_font.pack()
    button_color.pack()
    button_dark_theme.pack()
    button_light_theme.pack()
    button_logout.pack()

def change_color():
    global font_color
    color_code = colorchooser.askcolor(title="انتخاب رنگ")
    if color_code:
        font_color = color_code[1]
        msg_list.config(fg=font_color)

def apply_dark_theme():
    root_chatbot.configure(bg='black')
    msg_list.configure(bg='black', fg='white')
    entry_field.configure(bg='black', fg='white')
    send_button.configure(bg='black', fg='white')
    settings_button.configure(bg='black', fg='white')

def apply_light_theme():
    root_chatbot.configure(bg='white')
    msg_list.configure(bg='white', fg='black')
    entry_field.configure(bg='white', fg='black')
    send_button.configure(bg='white', fg='black')
    settings_button.configure(bg='white', fg='black')

def get_current_time():
    now = datetime.now()
    return now.strftime("%H:%M:%S")

def logout():
    root_chatbot.destroy()
    open_login()

def open_chatbot(name):
    global root_chatbot, msg_list, my_msg, entry_field, send_button, settings_button, frame
    root_chatbot = tk.Tk()
    root_chatbot.title("Chatbot_v4.0")
    frame = tk.Frame(root_chatbot)
    scrollbar = tk.Scrollbar(frame)
    msg_list = tk.Text(frame, height=20, width=50, yscrollcommand=scrollbar.set, font=current_font, fg=font_color, wrap='word')
    msg_list.tag_configure("right", justify="right")
    msg_list.pack(side=tk.LEFT)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    frame.pack()
    my_msg = tk.StringVar()
    entry_field = tk.Entry(root_chatbot, textvariable=my_msg, width=40, justify='right')
    entry_field.bind("<Return>", lambda event: send(name))
    entry_field.pack()
    send_button = tk.Button(root_chatbot, text="ارسال", command=lambda: send(name), width=10)
    send_button.pack()
    settings_button = tk.Button(root_chatbot, text="تنظیمات", command=open_settings, width=10)
    settings_button.pack()
    capabilities = (
        "به چت بات خوش آمدید \n"
        "لیست قابلیت‌ها: \n"
        "1- سلام و احوال‌پرسی کوتاه \n"
        "2- صحبت درباره موضوعات مختلف نظیر: \n"
        "    ورزش، سفر، و غیره \n"
        "3- نمایش وضعیت آب و هوا \n"
        "4- نمایش لیست بازی ها با استفاده از کامند /game \n"
        "5- تغییر تنظیمات رابط کاربری: تغییر فونت، رنگ متن، و تم (تیره و روشن) \n"
        "6- انجام انواع عملیات پیچیده ریاضی \n"
        "    مثال : (سلام 3+3 چند میشه؟) \n"
        "7- بررسی محتوای نامناسب: تشخیص و جلوگیری از استفاده از زبان نامناسب \n"
        "8- پرسیدن ساعت با جمله: ساعت چنده؟ \n"
        "9- خروج از حساب کاربری: امکان خروج از حساب و بازگشت به صفحه ورود \n"
    )
    for line in capabilities.split("\n"):
        msg_list.insert(tk.END, line + "\n", "right")
    root_chatbot.mainloop()

def extract_math_expression(msg):
    math_expression = re.findall(r"([0-9\+\-\*\/\.\(\)\^]+)", msg)
    return ''.join(math_expression)

def handle_command(msg):
    global last_command
    if msg == "تکرار":
        msg = last_command
    response = ""
    if msg == "/game":
        response = f"بازی های قابل اجرا: {', '.join(games)}"
    elif msg in games:
        response = play_game(msg)
    elif re.search(r"([0-9\+\-\*\/\.]+|\^|\(|\))", msg):
        math_expression = extract_math_expression(msg)
        try:
            expression = re.sub(r"(\d+)", r"\1.0", math_expression)
            result = sp.sympify(expression)
            response = f"پاسخ عبارت {expression} برابر است با: {result:.2f}"
        except Exception as e:
            response = f"خطا در انجام محاسبه: {e}"
    elif check_for_inappropriate_content(msg):
        response = "لطفاً از استفاده از زبان نامناسب خودداری کنید."
    elif msg == "ساعت چنده؟":
        response = f"ساعت فعلی ==> {get_current_time()}"
    elif msg == "آب و هوا":
        response = ask_for_location()
    elif msg == "":
        response = "خطا! ورودی خالیه لطفا یه چیزی تایپ کنید."
    elif msg in knowledge_base:
        response = knowledge_base[msg]
    else:
        unknown_command(msg)
        response = "در حال جستجو در مرورگر پیش‌فرض."
    last_command = msg
    return str(response)

def send(name):
    global last_command
    msg = my_msg.get()
    my_msg.set("")
    msg_list.insert(tk.END, f"{msg}: {name}\n", "right")
    msg_list.yview(tk.END)
    response = handle_command(msg)
    if response:
        msg_list.insert(tk.END, response + "\n", "right")
    msg_list.yview(tk.END)

print("اجرای صفحه ورود...")  # پیام دیباگ
open_login()
print("پایان برنامه.")  # پیام دیباگ