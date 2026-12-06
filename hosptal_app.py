import tkinter as gui
from tkinter import ttk as mgui
from tkinter import messagebox 
import sqlite3
import patient_db

class Main(gui.Tk):
    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_container()
        self.geometry("460x560")
        self.resizable(False, False)

        bg_canvas = gui.Canvas(
            self.container, highlightthickness=0, bg="#16221c"
        )
        bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Soft ambient shapes on the canvas to give depth behind the card
        bg_canvas.create_oval(-80, -80, 320, 320, fill="#244736", outline="")
        bg_canvas.create_oval(550, 260, 980, 680, fill="#1f3d30", outline="")
        bg_canvas.create_oval(420, -60, 760, 260, fill="#2d5441", outline="")

        card = gui.Frame(
            bg_canvas,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=28,
            pady=24
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        card = gui.Frame(
            self.container,
            bg="#232b27",
            highlightbackground="#5a6b60",
            highlightthickness=1,
            padx=28,
            pady=24
        )
        card.place(relx=0.5, rely=0.5, anchor="center")

        gui.Label(
            card, text="Sign In", bg="#232b27", fg="#ffffff",
            font=("Arial", 20, "bold")
        ).pack()

        gui.Label(
            card, text="Clinic Patient & Health Portal", bg="#232b27", fg="#cbd5cf",
            font=("Arial", 10)
        ).pack(pady=(2, 14))

        self.role_var = gui.StringVar(value="Employee")
        role_row = gui.Frame(card, bg="#232b27")
        role_row.pack(pady=(0, 10))
        for role in ("Employee", "Patient"):
            gui.Radiobutton(
                role_row, text=role, variable=self.role_var, value=role,
                bg="#232b27", fg="#ffffff", selectcolor="#1b2620",
                activebackground="#232b27", activeforeground="#ffffff"
            ).pack(side="left", padx=8)

        gui.Label(
            card, text="Username", bg="#232b27", fg="#d5ddd8",
            font=("Arial", 9)
        ).pack(anchor="w")
        self.login_entry = gui.Entry(
            card, width=28, bg="#2f3a34", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.login_entry.pack(ipady=6, pady=(2, 10))

        gui.Label(
            card, text="Password", bg="#232b27", fg="#d5ddd8",
            font=("Arial", 9)
        ).pack(anchor="w")
        self.password_entry = gui.Entry(
            card, width=28, show="*", bg="#2f3a34", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.password_entry.pack(ipady=6, pady=(2, 8))

        bottom_row = gui.Frame(card, bg="#232b27")
        bottom_row.pack(fill="x", pady=(2, 12))

        self.remember_var = gui.BooleanVar(value=False)
        gui.Checkbutton(
            bottom_row, text="Remember me", variable=self.remember_var,
            bg="#232b27", fg="#d5ddd8", selectcolor="#1b2620",
            activebackground="#232b27", activeforeground="#ffffff"
        ).pack(side="left")

        gui.Button(
            bottom_row, text="Forgot Password?", bg="#232b27", fg="#e2ece6",
            bd=0, highlightthickness=0, activebackground="#232b27",
            activeforeground="#ffffff", font=("Arial", 9, "underline"),
            command=lambda: messagebox.showinfo("Reset", "Contact clinic admin to reset password.")
        ).pack(side="right")

        gui.Button(
            card, text="Login", width=24, bg="#4a5850", fg="#ffffff",
            activebackground="#5c6c63", activeforeground="#ffffff",
            relief="flat", font=("Arial", 10, "bold"),
            command=self.handle_login
        ).pack(ipady=6, pady=(2, 10))

        acct_row = gui.Frame(card, bg="#232b27")
        acct_row.pack()
        gui.Label(
            acct_row, text="New here? ", bg="#232b27", fg="#cbd5cf",
            font=("Arial", 9)
        ).pack(side="left")
        gui.Button(
            acct_row, text="Create Account", bg="#232b27", fg="#ffffff",
            bd=0, highlightthickness=0, activebackground="#232b27",
            activeforeground="#ffffff", font=("Arial", 9, "bold", "underline"),
            command=lambda: messagebox.showinfo("Account", "Account creation coming soon.")
        ).pack(side="left")

    def handle_login(self):
        username = self.login_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Missing info", "Please enter both username and password.")
            return

        self.current_role = self.role_var.get()
        self.current_user = username
        self.show_menu()    

    def show_menu(self):
        self.clear_container()
        self.resizable(True, True)
        self.geometry("900x600")
        gui.Label(
            self.container,
            text=f"Signed in as {self.current_user} ({self.current_role})",
            font=("Arial", 10, "bold")
        ).pack(anchor="w")

        self.menu_panel = gui.Frame(
            self.container, width=0, height=220, bg="#e8eef5"
        )
        self.menu_panel.pack(anchor="nw", pady=(10, 0))
        self.menu_panel.pack_propagate(False)

        self.menu_width = 0
        self.target_menu_width = 220
        self.animate_menu_step()

    def animate_menu_step(self):
        if not self.menu_panel.winfo_exists():
            return

        if self.menu_width < self.target_menu_width:
            self.menu_width = min(self.menu_width + 20, self.target_menu_width)
            self.menu_panel.config(width=self.menu_width)
            self.after(15, self.animate_menu_step)
        else:
            gui.Label(
                self.menu_panel,
                text="Menu",
                bg="#e8eef5",
                font=("Arial", 12, "bold")
            ).pack(pady=(12, 8))

            if self.current_role == "Employee":
                gui.Button(self.menu_panel, text="Patient Records", width=18).pack(pady=4)
                gui.Button(self.menu_panel, text="Health Monitoring", width=18).pack(pady=4)
                gui.Button(self.menu_panel, text="Print Receipt", width=18).pack(pady=4)
            else:
                gui.Button(self.menu_panel, text="My Health Status", width=18).pack(pady=4)
                gui.Button(self.menu_panel, text="My Receipt", width=18).pack(pady=4)

            gui.Button(
                self.menu_panel,
                text="Sign Out",
                width=18,
                command=self.show_login
            ).pack(pady=(16, 4))
    
    
    def __init__(self):
        super().__init__()
        patient_db.init_db()

        self.container = gui.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.current_role = None
        self.current_user = None

        self.show_login()



    def save_patient(self):
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()

        if name == "":
            messagebox.showerror("Missing name", "Please enter the patient's name.")
            return
        if not all(char.isalpha() or char in " .-'" for char in name):
            messagebox.showerror("Invalid name", "Please enter a valid name (Letters, spaces, hyphens, apostrophes, and periods only).")
            return
        try:
            age = int(age)
        except ValueError:
            messagebox.showerror("Invalid age", "Please enter a valid age. numeric value only(1,2,3,4,...).")

        if age < 0 or age > 200:
            messagebox.showerror("Invalid age", "Please enter a valid age between 0 and 200.")
            return

        self.status_label.config(text=f"Valid patient: {name.title()}, age {age}")   

        try:
            new_id = patient_db.add_patient(name.title(), age)
        except sqlite3.Error as err:
            messagebox.showerror("Database error", str(err))
            return

        self.status_label.config(text=f"Saved! Patient ID: P{new_id:04d}")
        self.name_entry.delete(0, mgui.END)
        self.age_entry.delete(0, mgui.END)

        

    def refresh_table(self):
        for row in self.table.get_children():
            self.table.delete(row)

        for patient_id, name, age in patient_db.get_all_patients():
            self.table.insert("", "end", values=(f"P{patient_id:04d}", name, age))


    def on_row_select(self, event):
        selected = self.table.selection()
        if not selected:
            return

        row_values = self.table.item(selected[0], "values")
        # row_values is a tuple like ("P0001", "Juan Dela Cruz", "25")
        self.name_entry.delete(0, mgui.END)
        self.name_entry.insert(0, row_values[1])

        self.age_entry.delete(0, mgui.END)
        self.age_entry.insert(0, row_values[2])





        
if __name__ == "__main__":
    app = Main()
    
    app.mainloop()
