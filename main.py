import ttkbootstrap as tb
from ttkbootstrap.constants import *

class CyberpunkCalculator(tb.Window):
    def __init__(self):
        # 'cyborg' mavzusi — bu kalkulyator uchun eng dahshatli neon-dark UI hisoblanadi
        super().__init__(themename="cyborg", title="Cyber-Noir Calculator", resizable=(False, False))
        self.geometry("380x580")
        
        self.expression = ""
        
        # 1. Premium Displey qismi (Cyborg uslubida o'zi kontrast hosil qiladi)
        self.display_frame = tb.Frame(self, bootstyle="secondary", padding=20)
        self.display_frame.pack(fill=X, padx=15, pady=(25, 10))
        
        # Tarix ekrani
        self.history_label = tb.Label(
            self.display_frame, 
            text="", 
            font=("Consolas", 14), 
            anchor="e", 
            bootstyle="inverse-secondary"
        )
        self.history_label.pack(fill=X, pady=(0, 5))
        
        # Katta neon natija ekrani
        self.result_label = tb.Label(
            self.display_frame, 
            text="0", 
            font=("Consolas", 34, "bold"), 
            anchor="e", 
            bootstyle="inverse-secondary"
        )
        self.result_label.pack(fill=X)
        
        # 2. Tugmalar paneli
        self.btn_frame = tb.Frame(self, padding=10)
        self.btn_frame.pack(fill=BOTH, expand=True, padx=5, pady=5)
        
        # Grid o'lchamlari
        for i in range(4):
            self.btn_frame.columnconfigure(i, weight=1)
        for i in range(5):
            self.btn_frame.rowconfigure(i, weight=1)
            
        self.create_buttons()
        
        # Global klaviaturani ulash (Fokus muammosiz)
        self.bind_all("<Key>", self.on_key_press)
        self.focus_set()
        
    def create_buttons(self):
        # Har bir tugmaga o'ziga xos neon bootstyle beramiz:
        # Raqamlar - neon ko'k liniya (primary-outline)
        # Amallar - yorqin olovrang (warning)
        # Tenglik - neon yashil (success)
        buttons = [
            ('C', 0, 0, 'danger'),          ('(', 0, 1, 'dark'),      (')', 0, 2, 'dark'),     ('÷', 0, 3, 'warning'),
            ('7', 1, 0, 'primary-outline'), ('8', 1, 1, 'primary-outline'), ('9', 1, 2, 'primary-outline'), ('×', 1, 3, 'warning'),
            ('4', 2, 0, 'primary-outline'), ('5', 2, 1, 'primary-outline'), ('6', 2, 2, 'primary-outline'), ('-', 2, 3, 'warning'),
            ('1', 3, 0, 'primary-outline'), ('2', 3, 1, 'primary-outline'), ('3', 3, 2, 'primary-outline'), ('+', 3, 3, 'warning'),
            ('⌫', 4, 0, 'dark'),            ('0', 4, 1, 'primary-outline'), ('.', 4, 2, 'dark'),     ('=', 4, 3, 'success')
        ]
        
        style_manager = tb.Style()
        
        for text, row, col, bootstyle in buttons:
            btn = tb.Button(
                self.btn_frame, 
                text=text, 
                bootstyle=bootstyle,
                takefocus=False, # Klaviaturadan fokusni aslo o'g'irlamaydi
                command=lambda t=text: self.handle_input(t)
            )
            
            # Shriftlarni xavfsiz va tizimli kattalashtirish
            btn_style = btn.cget('style')
            style_manager.configure(btn_style, font=("Helvetica", 18, "bold"))
            
            btn.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")
            
    def handle_input(self, char):
        current_text = self.result_label.cget("text")
        
        if current_text in ["Xatolik", "Nolga bo'lish imkonsiz", "Sintaksis xato"]:
            self.expression = ""
            
        if char == 'C':
            self.expression = ""
            self.history_label.config(text="")
            self.result_label.config(text="0")
            
        elif char == '⌫':
            self.expression = self.expression[:-1]
            self.result_label.config(text=self.expression if self.expression else "0")
            
        elif char == '=':
            if self.expression:
                try:
                    formatted_expr = self.expression.replace('×', '*').replace('÷', '/')
                    result = eval(formatted_expr)
                    
                    if isinstance(result, float) and result.is_integer():
                        result = int(result)
                    elif isinstance(result, float):
                        result = round(result, 8)
                        
                    self.history_label.config(text=self.expression + " =")
                    self.result_label.config(text=str(result))
                    self.expression = str(result)
                except ZeroDivisionError:
                    self.result_label.config(text="Nolga bo'lish imkonsiz")
                    self.expression = ""
                except Exception:
                    self.result_label.config(text="Sintaksis xato")
                    self.expression = ""
        else:
            operators = ['+', '-', '×', '÷', '.']
            if char in operators and self.expression and self.expression[-1] in operators:
                self.expression = self.expression[:-1] + char
            else:
                self.expression += char
                
            self.result_label.config(text=self.expression)

    def on_key_press(self, event):
        char = event.char
        keysym = event.keysym
        
        if char in "0123456789.+-()":
            self.handle_input(char)
        elif char == "*":
            self.handle_input("×")
        elif char == "/":
            self.handle_input("÷")
        elif keysym in ["Return", "KP_Enter"]:
            self.handle_input("=")
        elif keysym == "BackSpace":
            self.handle_input("⌫")
        elif keysym == "Escape":
            self.handle_input("C")

if __name__ == "__main__":
    app = CyberpunkCalculator()
    app.mainloop()