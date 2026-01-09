import tkinter as tk
from securityObject.security import Security
class ATMInterface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.securitySystem = Security()
        self.title("ATM SIMULATEUR 2026")
        self.geometry("600x600")
        self.code_pin = ""
        self.configuration_style()
        self.creatScreen()
        self.creatSlot()
        self.creatKeyboard()
    def configuration_style(self):
        self.bg_screen = "black"
        self.fg_screen = "#00FF00"
    def creatScreen(self):
        self.screen = tk.Label(
            self, text="Welcome, insert your credit card",
            bg=self.bg_screen, fg=self.fg_screen,
            font=("Courier", 14, "bold"), height=5, width=25,
            relief="sunken", bd=5
        )
        self.screen.pack(pady=20)

    def creatKeyboard(self):
        self.key_frame = tk.Frame(self)
        self.key_frame.pack(pady=10)
        for i in range(1, 10):
            btn = tk.Button(self.key_frame, text=str(i), width=8, height=3, command=lambda x=i: self.add_digit(x))
            btn.grid(row=(i-1)//3, column=(i-1)%3, padx=2,pady=2)

        btn_clear = tk.Button(self.key_frame, text="clear", width=8, height=3, bg="red", command=self.clear_all)
        btn_clear.grid(row=3, column=0)

        btn_0 = tk.Button(self.key_frame, text="0", width=8, height=3, command=lambda: self.add_digit(0))
        btn_0.grid(row=3, column=1)
        btn_enter = tk.Button(self.key_frame, text="Enter",width=8, height=3, bg="green", command=lambda: self.enter_button(    ))
        btn_enter.grid(row=3, column=2)

    def creatSlot(self):
        self.btn_carte = tk.Button(self, text="💳 Insert credit card", font=("Arial", 10, "bold"),
                                  bg="lightblue", command=self.insertCard)
        self.btn_carte.pack(pady=20)
    def insertCard (self):
        self.code_pin = ""
        self.screen.config(text=f"CODE PIN :\n Enter your code PIN :")
    def add_digit(self, digit):
        self.code_pin += str(digit)
        jamming = "*" * len(self.code_pin)
        self.screen.config(text=f"CODE PIN :\n {jamming}")
    def clear_all(self):
        self.code_pin= ""
        self.screen.config(text="CODE PIN CLEAR :\n Enter your code PIN : ")
    def enter_button(self):
        if not self.securitySystem.checkPinFormat(self.code_pin):
            self.screen.config(text="ERROR: PIN must be \n4 digits", fg="red")
            self.code_pin = ""
            return
        if self.securitySystem.checkCodePinOk(self.code_pin):
            self.screen.config(text="ACCESS GRANTED", fg="green")
        else:
            self.screen.config(text="WRONG PIN", fg="red")
            self.code_pin = ""