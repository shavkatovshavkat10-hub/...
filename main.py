import tkinter as tk
import time

class PerfectWarningLock:
    def __init__(self, root):
        self.root = root
        self.root.title("System Warning")
        
        # 1. Ekranni to'liq qora va eng ustki qatlam qilish
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="#000000")
        
        # 5 daqiqalik (300 soniya) taymer
        self.start_time = time.time()
        self.duration = 300  
        
        # 2. Alt+F4 va barcha tizim oyna yopish urinishlarini yo'qqa chiqarish
        self.root.protocol("WM_DELETE_WINDOW", self.disable_event)
        
        # Klaviaturadagi xavfli kombinatsiyalarni Tkinter darajasida sindirish
        self.root.bind("<Alt-F4>", self.disable_event)
        self.root.bind("<Alt-Tab>", self.disable_event)
        self.root.bind("<Alt-KeyPress>", self.disable_event)
        
        # Kursor (sichqoncha) ni butunlay yashirish
        self.root.config(cursor="none")
        
        # 3. Orqa fondagi qulfcha logosi (To'q yashil)
        self.lock_bg = tk.Label(
            root, text="🔒", font=("Arial", 250), 
            fg="#002200", bg="#000000"
        )
        self.lock_bg.place(relx=0.5, rely=0.5, anchor="center")
        
        # 4. Qizil rangda o'chib-yonuvchi ogohlantirish matni
        self.warning_label = tk.Label(
            root, 
            text="DIQQAT!\nMA'LUMOTLAR O'G'IRLANMOQDA...", 
            font=("Courier New", 24, "bold"), 
            fg="#ff0000", bg="#000000",
            justify="center"
        )
        self.warning_label.place(relx=0.5, rely=0.4, anchor="center")
        
        self.is_visible = True
        self.blink()
        
        # 5. Faqat raqam kiritishni tekshirish qoidasi (Validation)
        self.vcmd = (self.root.register(self.validate_numbers), '%P')
        
        # Parol kiritish sathi
        self.entry = tk.Entry(
            root, font=("Courier New", 24),
            bg="#000000", fg="#555555", bd=0,
            highlightthickness=1, highlightbackground="#111", 
            highlightcolor="#ff0000", justify="center", width=16,
            validate="key", validatecommand=self.vcmd  # Faqat raqam tekshiruvi aktiv
        )
        self.entry.place(relx=0.5, rely=0.65, anchor="center")
        
        # "kodni kiriting" matnini o'rnatish
        self.placeholder = "kodni kiriting"
        self.entry.insert(0, self.placeholder)
        
        # Hodisalarni bog'lash
        self.entry.bind("<FocusIn>", self.clear_placeholder)
        self.entry.bind("<FocusOut>", self.add_placeholder)
        self.entry.bind("<KeyRelease>", self.check_password)
        
        # Sichqoncha va klaviatura kursorini majburan ushlab turish
        self.root.bind("<Button-1>", self.keep_focus)
        self.root.bind("<Any-KeyPress>", self.keep_focus)
        
        # Birinchi marta ochilganda placeholder ko'rinishi uchun birozdan keyin fokus beramiz
        self.root.after(500, self.init_focus)
        
        # Vaqtni fonda tekshirib turish
        self.check_time()

    def disable_event(self, event=None):
        # Alt+F4 bosilganda shunchaki bu funksiya ishlaydi va oyna yopilmaydi
        return "break"

    def keep_focus(self, event=None):
        self.entry.focus_set()

    def init_focus(self):
        self.entry.focus_set()
        self.refocus()

    def refocus(self):
        # Har 100 millisekundda oynani va fokusni zaxiralash
        self.entry.focus_set()
        self.root.lift()
        self.root.attributes("-topmost", True)
        self.root.after(100, self.refocus)

    def blink(self):
        if self.is_visible:
            self.warning_label.configure(fg="#000000")
            self.is_visible = False
        else:
            self.warning_label.configure(fg="#ff0000")
            self.is_visible = True
        self.root.after(1000, self.blink)

    # FAQAT RAQAM kiritishga ruxsat berish funksiyasi
    def validate_numbers(self, text):
        # Agar placeholder turgan bo'lsa yoki matn bo'sh bo'lsa ruxsat beradi
        if text == self.placeholder or text == "":
            return True
        # Kiritilayotgan narsa faqat raqam bo'lsagina ruxsat beradi
        if text.isdigit():
            return True
        return False

    def clear_placeholder(self, event):
        if self.entry.get() == self.placeholder:
            self.entry.delete(0, tk.END)
            self.entry.config(fg="#ff0000", show="*")

    def add_placeholder(self, event):
        if not self.entry.get():
            self.entry.config(show="")
            self.entry.insert(0, self.placeholder)
            self.entry.config(fg="#555555")

    def check_password(self, event):
        if self.entry.get() == "1234":
            self.root.destroy()

    def check_time(self):
        current_time = time.time()
        if current_time - self.start_time > self.duration:
            self.root.destroy()
        else:
            self.root.after(1000, self.check_time)

if __name__ == "__main__":
    root = tk.Tk()
    app = PerfectWarningLock(root)
    root.mainloop()