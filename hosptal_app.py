from datetime import datetime
import tkinter as gui
from tkinter import ttk as mgui
from tkinter import messagebox 
import sqlite3
import patient_db

class Main(gui.Tk):
    #little functions/methods
    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def bind_enter(self, widget, target):
        def on_enter(event):
            if callable(target):
                target()
            else:
                target.focus_set()
            return "break"

        widget.bind("<Return>", on_enter)
        widget.bind("<KP_Enter>", on_enter)
        
    def toggle_password(self):
        if self.show_pass_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def center_window(self, width, height):
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self.geometry(f"{width}x{height}+{x}+{y}")

    def toggle_password(self):
        if self.show_pass_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def create_nature_canvas(self, parent):
        canvas = gui.Canvas(parent, bg="#16221c", highlightthickness=0)
        canvas.bind("<Configure>", lambda event, c=canvas: self.draw_nature_art(c))
        return canvas

    def draw_nature_art(self, canvas):
        if not canvas.winfo_exists():
            return

        canvas.delete("bg_art")
        w = canvas.winfo_width()
        h = canvas.winfo_height()
        if w <= 1 or h <= 1:
            return

        
        canvas.create_oval(
            w - 340, -140, w + 140, 340,
            fill="#1d362a", outline="", tags="bg_art"
        )
        canvas.create_oval(
            w - 250, -90, w + 90, 250,
            fill="#244736", outline="", tags="bg_art"
        )
        canvas.create_oval(
            -160, h - 280, 260, h + 140,
            fill="#1b3026", outline="", tags="bg_art"
        )
        canvas.create_oval(
            w - 420, h - 320, w + 120, h + 220,
            fill="#1f3d30", outline="", tags="bg_art"
        )


        canvas.create_oval(
            w - 380, -180, w + 180, 380,
            outline="#2f5945", width=1, tags="bg_art"
        )
        canvas.create_oval(
            -200, h - 320, 300, h + 180,
            outline="#2a4f3d", width=1, tags="bg_art"
        )

        
        canvas.create_polygon(
            w - 45, h - 25,
            w - 135, h - 65,
            w - 165, h - 150,
            w - 80, h - 120,
            fill="#274c3b", smooth=True, tags="bg_art"
        )
        canvas.create_polygon(
            w - 30, h - 20,
            w - 50, h - 125,
            w + 15, h - 175,
            w + 25, h - 75,
            fill="#2d5744", smooth=True, tags="bg_art"
        )

        
        cx, cy = w - 70, h - 70
        canvas.create_rectangle(
            cx - 8, cy - 24, cx + 8, cy + 24,
            fill="#1b3328", outline="#2e5643", width=1, tags="bg_art"
        )
        canvas.create_rectangle(
            cx - 24, cy - 8, cx + 24, cy + 8,
            fill="#1b3328", outline="#2e5643", width=1, tags="bg_art"
        )
    
    #big functions
    def show_login(self):
        self.clear_container()
        self.center_window(460, 560)
        self.resizable(False, False)
        self.title("Sign in")

        bg_canvas = gui.Canvas(
            self.container, highlightthickness=0, bg="#16221c"
        )
        bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)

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

        gui.Label(
            card, text="Sign In", bg="#26332c", fg="#ffffff",
            font=("Arial", 20, "bold")
        ).pack()

        gui.Label(
            card, text="Hospital ni Archei", bg="#26332c", fg="#cbd5cf",
            font=("Arial", 10)
        ).pack(pady=(2, 14))

        gui.Label(
            card, text="Username", bg="#26332c", fg="#d5ddd8",
            font=("Arial", 9)
        ).pack(anchor="w")
        self.login_entry = gui.Entry(
            card, width=28, bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.login_entry.pack(ipady=6, pady=(2, 10))

        gui.Label(
            card, text="Password", bg="#26332c", fg="#d5ddd8",
            font=("Arial", 9)
        ).pack(anchor="w")
        self.password_entry = gui.Entry(
            card, width=28, show="*", bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.password_entry.pack(ipady=6, pady=(1, 4))

        self.login_entry.focus_set()
        self.bind_enter(self.login_entry, self.password_entry)
        self.bind_enter(self.password_entry, self.handle_login)


        self.show_pass_var = gui.BooleanVar(value=False)
        gui.Checkbutton(
            card,
            text="Show password",
            variable=self.show_pass_var,
            bg="#26332c",
            fg="#d5ddd8",
            selectcolor="#1b2620",
            activebackground="#26332c",
            activeforeground="#ffffff",
            command=self.toggle_password,
        ).pack(anchor="w", pady=(0, 6))

        bottom_row = gui.Frame(card, bg="#26332c")
        bottom_row.pack(fill="x", pady=(2, 12))


        gui.Button(
            bottom_row, text="Forgot Password?", bg="#26332c", fg="#e2ece6",
            bd=0, highlightthickness=0, activebackground="#26332c",
            activeforeground="#ffffff", font=("Arial", 9, "underline"),
            command=lambda: messagebox.showinfo("Reset", "Contact clinic admin to reset password.")
        ).pack(padx=60)

        gui.Button(
            card, text="Login", width=24, bg="#4a5850", fg="#ffffff",
            activebackground="#5c6c63", activeforeground="#ffffff",
            relief="flat", font=("Arial", 10, "bold"),
            command=self.handle_login
        ).pack(ipady=6, pady=(2, 10))

        acct_row = gui.Frame(card, bg="#26332c")
        acct_row.pack()
        gui.Label(
            acct_row, text="New here? ", bg="#26332c", fg="#cbd5cf",
            font=("Arial", 9)
        ).pack(side="left")
        gui.Button(
            acct_row, text="Create Account", bg="#26332c", fg="#ffffff",
            bd=0, highlightthickness=0, activebackground="#26332c",
            activeforeground="#ffffff", font=("Arial", 9, "bold", "underline"),
            command=self.show_signup
        ).pack(side="left")

    def handle_login(self):
        username = self.login_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror("Missing info", "Please enter both username and password.")
            return

        user = patient_db.authenticate_user(username, password)
        if user is None:
            messagebox.showerror("Login failed", "Invalid username or password.")
            return

        self.current_user, self.current_role = user

        if self.current_role == "Employee":
            self.show_employee_window()
        else:
            self.show_patient_window()
        

    def show_signup(self):
        self.clear_container()
        self.center_window(560, 620)
        self.resizable(False, False)
        self.title("Create Account")

        bg_canvas = gui.Canvas(
            self.container, highlightthickness=0, bg="#16221c"
        )
        bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)

        bg_canvas.create_oval(-80, -80, 320, 320, fill="#244736", outline="")
        bg_canvas.create_oval(550, 260, 980, 680, fill="#1f3d30", outline="")
        bg_canvas.create_oval(420, -60, 760, 260, fill="#2d5441", outline="")

        card = gui.Frame(
            bg_canvas,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=28,
            pady=22,
        )
        card.place(relx=0.5, rely=0.5, anchor="center", width=480)

        gui.Label(
            card, text="Create Account", bg="#26332c", fg="#ffffff",
            font=("Arial", 18, "bold")
        ).pack()

        gui.Label(
            card, text="Register new account", bg="#26332c", fg="#cbd5cf",
            font=("Arial", 10)
        ).pack(pady=(2, 14))

        gui.Label(
            card, text="Name", bg="#26332c", fg="#ffffff",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(0, 4))

        name_row = gui.Frame(card, bg="#26332c")
        name_row.pack(fill="x", pady=(0, 12))
        name_row.columnconfigure((0, 1, 2), weight=1)

        self.first_name_entry = gui.Entry(
            name_row, bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.first_name_entry.grid(row=0, column=0, sticky="ew", ipady=5, padx=(0, 6))
        gui.Label(
            name_row, text="First Name", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        self.middle_name_entry = gui.Entry(
            name_row, bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.middle_name_entry.grid(row=0, column=1, sticky="ew", ipady=5, padx=3)
        gui.Label(
            name_row, text="Middle Name", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=1, sticky="w", padx=3, pady=(2, 0))

        self.last_name_entry = gui.Entry(
            name_row, bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.last_name_entry.grid(row=0, column=2, sticky="ew", ipady=5, padx=(6, 0))
        gui.Label(
            name_row, text="Last Name", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=2, sticky="w", padx=(6, 0), pady=(2, 0))

        gui.Label(
            card, text="Date of Birth", bg="#26332c", fg="#ffffff",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(0, 4))

        dob_row = gui.Frame(card, bg="#26332c")
        dob_row.pack(anchor="w", pady=(0, 12))

        years = [str(y) for y in range(2026, 1900, -1)]
        months = [f"{m:02d}" for m in range(1, 13)]
        days = [f"{d:02d}" for d in range(1, 32)]

        self.dob_year = mgui.Combobox(dob_row, values=years, width=8, state="readonly")
        self.dob_year.grid(row=0, column=0, padx=(0, 8))
        self.dob_year.set("2005")
        gui.Label(
            dob_row, text="Year", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        self.dob_month = mgui.Combobox(dob_row, values=months, width=6, state="readonly")
        self.dob_month.grid(row=0, column=1, padx=(0, 8))
        self.dob_month.set("01")
        gui.Label(
            dob_row, text="Month", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=1, sticky="w", pady=(2, 0))

        self.dob_day = mgui.Combobox(dob_row, values=days, width=6, state="readonly")
        self.dob_day.grid(row=0, column=2)
        self.dob_day.set("01")
        gui.Label(
            dob_row, text="Day", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=2, sticky="w", pady=(2, 0))

        gui.Label(
            card, text="Address", bg="#26332c", fg="#ffffff",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(0, 4))

        self.address_entry = gui.Entry(
            card, bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.address_entry.pack(fill="x", ipady=6)
        gui.Label(
            card,
            text="Street Address, Barangay, City / Municipality, Province, Country",
            bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).pack(anchor="w", pady=(2, 12))

        gui.Label(
            card, text="Account Username & Password", bg="#26332c", fg="#ffffff",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(0, 4))

        cred_row = gui.Frame(card, bg="#26332c")
        cred_row.pack(fill="x", pady=(0, 16))
        cred_row.columnconfigure((0, 1), weight=1)

        self.signup_user_entry = gui.Entry(
            cred_row, bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.signup_user_entry.grid(row=0, column=0, sticky="ew", ipady=5, padx=(0, 6))
        gui.Label(
            cred_row, text="Username", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        self.signup_pass_entry = gui.Entry(
            cred_row, show="*", bg="#36473e", fg="#ffffff",
            insertbackground="#ffffff", relief="flat", font=("Arial", 10)
        )
        self.signup_pass_entry.grid(row=0, column=1, sticky="ew", ipady=5, padx=(6, 0))
        gui.Label(
            cred_row, text="Password", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)
        ).grid(row=1, column=1, sticky="w", padx=(6, 0), pady=(2, 0))

        gui.Button(
            card, text="Register", width=24, bg="#4a5850", fg="#ffffff",
            activebackground="#5c6c63", activeforeground="#ffffff",
            relief="flat", font=("Arial", 10, "bold"),
            command=self.handle_signup
        ).pack(ipady=6, pady=(2, 8))

        gui.Button(
            card, text="Back to Sign In", bg="#26332c", fg="#e2ece6",
            bd=0, highlightthickness=0, activebackground="#26332c",
            activeforeground="#ffffff", font=("Arial", 9, "underline"),
            command=self.show_login
        ).pack()

        self.first_name_entry.focus_set()
        self.bind_enter(self.first_name_entry, self.middle_name_entry)
        self.bind_enter(self.middle_name_entry, self.last_name_entry)
        self.bind_enter(self.last_name_entry, self.dob_year)
        self.bind_enter(self.dob_year, self.dob_month)
        self.bind_enter(self.dob_month, self.dob_day)
        self.bind_enter(self.dob_day, self.address_entry)
        self.bind_enter(self.address_entry, self.signup_user_entry)
        self.bind_enter(self.signup_user_entry, self.signup_pass_entry)
        self.bind_enter(self.signup_pass_entry, self.handle_signup)


    def handle_signup(self):
        username = self.signup_user_entry.get().strip()
        password = self.signup_pass_entry.get().strip()
        first_name = self.first_name_entry.get().strip()
        middle_name = self.middle_name_entry.get().strip()
        last_name = self.last_name_entry.get().strip()
        year = self.dob_year.get().strip()
        month = self.dob_month.get().strip()
        day = self.dob_day.get().strip()
        dob = f"{year}-{month}-{day}" if (year and month and day) else ""
        address = self.address_entry.get().strip()

        if (
            not username
            or not password
            or not first_name
            or not middle_name
            or not last_name
            or not dob
            or not address
        ):
            messagebox.showerror("Missing info", "Please fill in all required fields.")
            return

        for part in (first_name, middle_name, last_name):
            if not all(char.isalpha() or char in " .-'" for char in part):
                messagebox.showerror(
                    "Invalid name",
                    "Names must contain letters, spaces, hyphens, apostrophes, or periods only."
                )
                return

        try:
            datetime.strptime(dob, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Invalid date", "Please select a valid Date of Birth.")
            return

        try:
            patient_db.create_user(
                username,
                password,
                first_name,
                middle_name,
                last_name,
                dob,
                address,
            )
        except sqlite3.IntegrityError:
            messagebox.showerror("Duplicate user", "That username already exists.")
            return
        except sqlite3.Error as err:
            messagebox.showerror("Database error", str(err))
            return

        messagebox.showinfo("Account Created", f"Patient account created for {username}.")
        self.show_login()

#=========MENU=============================DASHBOARD=======================MAIN====================================#


#=========MENU=============================DASHBOARD=======================MAIN====================================#

    def setup_table_style(self):
        style = mgui.Style()
        style.theme_use("clam")
        style.configure(
            "Clinic.Treeview",
            background="#26332c",
            foreground="#ffffff",
            fieldbackground="#26332c",
            rowheight=28,
            borderwidth=0,
            font=("Arial", 9),
        )
        style.configure(
            "Clinic.Treeview.Heading",
            background="#36473e",
            foreground="#ffffff",
            relief="flat",
            font=("Arial", 9, "bold"),
        )
        style.map(
            "Clinic.Treeview",
            background=[("selected", "#4a6b5b")],
            foreground=[("selected", "#ffffff")],
        )

    def show_employee_window(self):
        self.clear_container()
        self.center_window(1060, 680)
        self.resizable(True, True)
        self.title("Hospital ni Archei - Employee Portal")
        self.container.config(bg="#16221c")
        self.setup_table_style()

        top_bar = gui.Frame(self.container, bg="#1f2d26", height=50)
        top_bar.pack(fill="x")
        top_bar.pack_propagate(False)

        gui.Button(
            top_bar,
            text="☰ Menu",
            bg="#36473e",
            fg="#ffffff",
            activebackground="#4a5850",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=12,
            command=self.toggle_menu,
        ).pack(side="left", padx=12, pady=9)

        gui.Label(
            top_bar,
            text="Hospital ni Archei  |  Employee Portal",
            bg="#1f2d26",
            fg="#ffffff",
            font=("Arial", 12, "bold"),
        ).pack(side="left", padx=4)

        gui.Label(
            top_bar,
            text=f"Staff: {self.current_user}",
            bg="#1f2d26",
            fg="#8ab39e",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=16)

        body = gui.Frame(self.container, bg="#16221c")
        body.pack(fill="both", expand=True)

        self.menu_panel = gui.Frame(
            body,
            width=0,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
        )
        self.menu_panel.pack(side="left", fill="y")
        self.menu_panel.pack_propagate(False)

        self.content_area = self.create_nature_canvas(body)
        self.content_area.pack(side="left", fill="both", expand=True)

        self.menu_open = True
        self.menu_width = 0
        self.target_menu_width = 220
        self.build_employee_menu()
        self.animate_menu_step()
        self.show_employee_dashboard()

    def build_employee_menu(self):
        gui.Label(
            self.menu_panel,
            text="EMPLOYEE MENU",
            bg="#26332c",
            fg="#8ab39e",
            font=("Arial", 9, "bold"),
        ).pack(anchor="w", padx=16, pady=(16, 10))

        employee_items = [
            ("Dashboard", self.show_employee_dashboard),
            ("Patient Records", self.show_patient_records),
            ("Manage User Roles", self.show_manage_roles),
            ("Print Receipt", self.show_print_receipt),
        ]

        for label, action in employee_items:
            gui.Button(
                self.menu_panel,
                text=label,
                anchor="w",
                padx=14,
                bg="#36473e",
                fg="#ffffff",
                activebackground="#4a5850",
                activeforeground="#ffffff",
                relief="flat",
                font=("Arial", 10),
                command=action,
            ).pack(fill="x", padx=12, pady=4, ipady=5)

        gui.Button(
            self.menu_panel,
            text="Sign Out",
            anchor="w",
            padx=14,
            bg="#4a2c2c",
            fg="#ffffff",
            activebackground="#633a3a",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            command=self.show_login,
        ).pack(side="bottom", fill="x", padx=12, pady=14, ipady=5)

    def show_employee_dashboard(self):
        self.clear_content()
        patient_users, employees, records = patient_db.get_dashboard_counts()
        profile = patient_db.get_user_profile(self.current_user) or (
            "Clinic", "", "Staff", "N/A", "Main Clinic", "Employee"
        )
        first_name, middle_name, last_name, dob, address, role = profile

        gui.Label(
            self.content_area,
            text="Employee Dashboard",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(20, 0))

        gui.Label(
            self.content_area,
            text=f"Welcome, {first_name} {last_name}  •  Clinic Operations Overview",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 16))

        stats_row = gui.Frame(self.content_area, bg="#16221c")
        stats_row.pack(fill="x", padx=24, pady=(0, 16))
        stats_row.columnconfigure((0, 1, 2), weight=1)

        cards = [
            ("Registered Patients", str(patient_users), "Accounts with Patient role"),
            ("Clinic Employees", str(employees), "Active staff accounts"),
            ("Medical Records", str(records), "Saved patient entries"),
        ]

        for col, (title, value, subtitle) in enumerate(cards):
            card = gui.Frame(
                stats_row,
                bg="#26332c",
                highlightbackground="#8ab39e",
                highlightthickness=1,
                padx=18,
                pady=14,
            )
            card.grid(
                row=0,
                column=col,
                sticky="ew",
                padx=(0 if col == 0 else 8, 0 if col == 2 else 8),
            )

            gui.Label(card, text=title, bg="#26332c", fg="#cbd5cf", font=("Arial", 10)).pack(anchor="w")
            gui.Label(card, text=value, bg="#26332c", fg="#ffffff", font=("Arial", 24, "bold")).pack(anchor="w", pady=(4, 2))
            gui.Label(card, text=subtitle, bg="#26332c", fg="#8ab39e", font=("Arial", 8)).pack(anchor="w")

        staff_card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=20,
            pady=16,
        )
        staff_card.pack(fill="x", padx=24, pady=(0, 16))

        gui.Label(
            staff_card,
            text="Employee Information",
            bg="#26332c",
            fg="#ffffff",
            font=("Arial", 13, "bold"),
        ).pack(anchor="w", pady=(0, 8))

        staff_info = [
            ("Staff Name:", f"{first_name} {middle_name} {last_name}".strip()),
            ("Username:", self.current_user),
            ("Role:", role),
            ("Date of Birth:", dob),
            ("Address:", address),
        ]
        for label, val in staff_info:
            row = gui.Frame(staff_card, bg="#26332c")
            row.pack(fill="x", pady=2)
            gui.Label(row, text=label, width=16, anchor="w", bg="#26332c", fg="#8ab39e", font=("Arial", 10, "bold")).pack(side="left")
            gui.Label(row, text=val, anchor="w", bg="#26332c", fg="#ffffff", font=("Arial", 10)).pack(side="left")

        quick_card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=20,
            pady=16,
        )
        quick_card.pack(fill="x", padx=24)

        gui.Label(
            quick_card,
            text="Staff Quick Actions",
            bg="#26332c",
            fg="#ffffff",
            font=("Arial", 13, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        btn_row = gui.Frame(quick_card, bg="#26332c")
        btn_row.pack(anchor="w")

        gui.Button(
            btn_row,
            text="Open Patient Records",
            bg="#4a5850",
            fg="#ffffff",
            activebackground="#5c6c63",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=self.show_patient_records,
        ).pack(side="left", padx=(0, 10))

        gui.Button(
            btn_row,
            text="Promote Patient to Employee",
            bg="#36473e",
            fg="#ffffff",
            activebackground="#4a5850",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=self.show_manage_roles,
        ).pack(side="left", padx=(0, 10))

        gui.Button(
            btn_row,
            text="Print Clinic Receipt",
            bg="#36473e",
            fg="#ffffff",
            activebackground="#4a5850",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=self.show_print_receipt,
        ).pack(side="left")


    def show_patient_records(self):
        self.clear_content()
        self.selected_patient_id = None

        gui.Label(
            self.content_area,
            text="Patient Records Management",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(16, 0))

        gui.Label(
            self.content_area,
            text="Create, view, update, and delete patient medical records",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 12))

        form_card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=18,
            pady=14,
        )
        form_card.pack(fill="x", padx=24, pady=(0, 12))

        top_fields = gui.Frame(form_card, bg="#26332c")
        top_fields.pack(fill="x", pady=(0, 8))
        top_fields.columnconfigure(1, weight=2)
        top_fields.columnconfigure(3, weight=1)

        gui.Label(top_fields, text="Patient ID:", bg="#26332c", fg="#8ab39e", font=("Arial", 9, "bold")).grid(row=0, column=0, sticky="w", padx=(0, 6))
        self.rec_id_label = gui.Label(top_fields, text="NEW RECORD", bg="#36473e", fg="#ffffff", font=("Arial", 9, "bold"), padx=10, pady=4)
        self.rec_id_label.grid(row=0, column=1, sticky="w", padx=(0, 14))

        gui.Label(top_fields, text="Link Account (Optional):", bg="#26332c", fg="#8ab39e", font=("Arial", 9, "bold")).grid(row=0, column=2, sticky="w", padx=(0, 6))
        reg_patients = patient_db.get_registered_patients()
        self.linked_user_map = {"None (Walk-in)": ("", "", "")}
        for uname, fn, mn, ln, dob in reg_patients:
            full = f"{fn} {mn} {ln}".strip()
            label = f"{uname} ({full})"
            self.linked_user_map[label] = (uname, full, dob)

        self.rec_link_combo = mgui.Combobox(
            top_fields, values=list(self.linked_user_map.keys()), state="readonly", width=28
        )
        self.rec_link_combo.grid(row=0, column=3, sticky="ew")
        self.rec_link_combo.set("None (Walk-in)")
        self.rec_link_combo.bind("<<ComboboxSelected>>", self.on_linked_patient_pick)

        mid_fields = gui.Frame(form_card, bg="#26332c")
        mid_fields.pack(fill="x", pady=(0, 8))
        mid_fields.columnconfigure(0, weight=3)
        mid_fields.columnconfigure(1, weight=1)
        mid_fields.columnconfigure(2, weight=1)

        gui.Label(mid_fields, text="Patient Full Name", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)).grid(row=0, column=0, sticky="w")
        self.rec_name_entry = gui.Entry(mid_fields, bg="#36473e", fg="#ffffff", insertbackground="#ffffff", relief="flat", font=("Arial", 10))
        self.rec_name_entry.grid(row=1, column=0, sticky="ew", ipady=5, padx=(0, 10))

        gui.Label(mid_fields, text="Age", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)).grid(row=0, column=1, sticky="w")
        self.rec_age_entry = gui.Entry(mid_fields, bg="#36473e", fg="#ffffff", insertbackground="#ffffff", relief="flat", font=("Arial", 10))
        self.rec_age_entry.grid(row=1, column=1, sticky="ew", ipady=5, padx=(0, 10))

        gui.Label(mid_fields, text="Consultation Fee (PHP)", bg="#26332c", fg="#cbd5cf", font=("Arial", 8)).grid(row=0, column=2, sticky="w")
        self.rec_fee_entry = gui.Entry(mid_fields, bg="#36473e", fg="#ffffff", insertbackground="#ffffff", relief="flat", font=("Arial", 10))
        self.rec_fee_entry.grid(row=1, column=2, sticky="ew", ipady=5)
        self.rec_fee_entry.insert(0, "500.00")

        medical_fields = gui.Frame(form_card, bg="#26332c")
        medical_fields.pack(fill="x", pady=(0, 10))
        medical_fields.columnconfigure((0, 1, 2), weight=1)

        gui.Label(
            medical_fields,
            text="Clinical Details & Health Monitoring",
            bg="#26332c",
            fg="#8ab39e",
            font=("Arial", 9, "bold"),
        ).grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 4))

        for column, (label, attribute) in enumerate(
            (
                ("Diagnosis", "rec_diagnosis_entry"),
                ("Symptoms", "rec_symptoms_entry"),
                ("Prescription", "rec_prescription_entry"),
            )
        ):
            gui.Label(
                medical_fields,
                text=label,
                bg="#26332c",
                fg="#cbd5cf",
                font=("Arial", 8),
            ).grid(row=1, column=column, sticky="w", padx=(0, 10), pady=(0, 2))
            entry = gui.Entry(
                medical_fields,
                bg="#36473e",
                fg="#ffffff",
                insertbackground="#ffffff",
                relief="flat",
                font=("Arial", 10),
            )
            entry.grid(
                row=2,
                column=column,
                sticky="ew",
                ipady=5,
                padx=(0, 10),
                pady=(0, 6),
            )
            setattr(self, attribute, entry)

        monitoring_fields = (
            ("Blood Pressure (e.g. 120/80)", "rec_bp_entry"),
            ("Temperature (°C)", "rec_temp_entry"),
        )
        for column, (label, attribute) in enumerate(monitoring_fields):
            gui.Label(
                medical_fields,
                text=label,
                bg="#26332c",
                fg="#cbd5cf",
                font=("Arial", 8),
            ).grid(row=3, column=column, sticky="w", padx=(0, 10), pady=(0, 2))
            entry = gui.Entry(
                medical_fields,
                bg="#36473e",
                fg="#ffffff",
                insertbackground="#ffffff",
                relief="flat",
                font=("Arial", 10),
            )
            entry.grid(
                row=4,
                column=column,
                sticky="ew",
                ipady=5,
                padx=(0, 10),
                pady=(0, 6),
            )
            setattr(self, attribute, entry)

        gui.Label(
            medical_fields,
            text="Condition Status",
            bg="#26332c",
            fg="#cbd5cf",
            font=("Arial", 8),
        ).grid(row=3, column=2, sticky="w", padx=(0, 10), pady=(0, 2))
        self.rec_status_combo = mgui.Combobox(
            medical_fields,
            values=[
                "Stable",
                "Under Observation",
                "Follow-up Required",
                "Cleared / Recovered",
            ],
            state="readonly",
        )
        self.rec_status_combo.grid(
            row=4,
            column=2,
            sticky="ew",
            padx=(0, 10),
            pady=(0, 6),
        )

        gui.Label(
            medical_fields,
            text="Other Vitals",
            bg="#26332c",
            fg="#cbd5cf",
            font=("Arial", 8),
        ).grid(row=5, column=0, columnspan=3, sticky="w", pady=(0, 2))
        self.rec_other_vitals_entry = gui.Entry(
            medical_fields,
            bg="#36473e",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
            font=("Arial", 10),
        )
        self.rec_other_vitals_entry.grid(
            row=6,
            column=0,
            columnspan=3,
            sticky="ew",
            ipady=5,
            padx=(0, 10),
            pady=(0, 6),
        )

        btn_bar = gui.Frame(form_card, bg="#26332c")
        btn_bar.pack(fill="x")

        gui.Button(
            btn_bar, text="+ Add Record", bg="#3d6b52", fg="#ffffff",
            activebackground="#4d8265", activeforeground="#ffffff",
            relief="flat", font=("Arial", 9, "bold"), padx=12, pady=5,
            command=self.create_patient_record,
        ).pack(side="left", padx=(0, 8))

        gui.Button(
            btn_bar, text="Update Selected", bg="#4a5850", fg="#ffffff",
            activebackground="#5c6c63", activeforeground="#ffffff",
            relief="flat", font=("Arial", 9, "bold"), padx=12, pady=5,
            command=self.update_patient_record,
        ).pack(side="left", padx=(0, 8))

        gui.Button(
            btn_bar, text="Delete Selected", bg="#6b3232", fg="#ffffff",
            activebackground="#853e3e", activeforeground="#ffffff",
            relief="flat", font=("Arial", 9, "bold"), padx=12, pady=5,
            command=self.delete_patient_record,
        ).pack(side="left", padx=(0, 8))

        gui.Button(
            btn_bar, text="Clear Form", bg="#36473e", fg="#cbd5cf",
            activebackground="#4a5850", activeforeground="#ffffff",
            relief="flat", font=("Arial", 9), padx=10, pady=5,
            command=self.clear_patient_form,
        ).pack(side="left")

        gui.Button(
            btn_bar, text="Export All (.txt)", bg="#36473e", fg="#8ab39e",
            activebackground="#4a5850", activeforeground="#ffffff",
            relief="flat", font=("Arial", 9, "bold"), padx=12, pady=5,
            command=self.export_records_txt,
        ).pack(side="right")

        # Search + Table Card
        table_card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=14,
            pady=12,
        )
        table_card.pack(fill="both", expand=True, padx=24, pady=(0, 16))

        search_row = gui.Frame(table_card, bg="#26332c")
        search_row.pack(fill="x", pady=(0, 8))

        gui.Label(search_row, text="Search Records:", bg="#26332c", fg="#cbd5cf", font=("Arial", 9, "bold")).pack(side="left", padx=(0, 8))
        self.rec_search_entry = gui.Entry(search_row, width=30, bg="#36473e", fg="#ffffff", insertbackground="#ffffff", relief="flat", font=("Arial", 9))
        self.rec_search_entry.pack(side="left", ipady=4, padx=(0, 8))
        self.rec_search_entry.bind("<KeyRelease>", lambda e: self.refresh_patient_table())

        gui.Label(search_row, text="Click any row to edit or delete", bg="#26332c", fg="#8ab39e", font=("Arial", 8)).pack(side="right")

        cols = (
            "id",
            "name",
            "age",
            "diagnosis",
            "symptoms",
            "vitals",
            "prescription",
            "fee",
            "updated",
        )
        self.patient_table = mgui.Treeview(
            table_card, columns=cols, show="headings", style="Clinic.Treeview", height=8
        )
        self.patient_table.heading("id", text="Patient ID")
        self.patient_table.heading("name", text="Patient Name")
        self.patient_table.heading("age", text="Age")
        self.patient_table.heading("diagnosis", text="Diagnosis")
        self.patient_table.heading("symptoms", text="Symptoms")
        self.patient_table.heading("vitals", text="Vitals")
        self.patient_table.heading("prescription", text="Prescription")
        self.patient_table.heading("fee", text="Fee (PHP)")
        self.patient_table.heading("updated", text="Last Updated")

        self.patient_table.column("id", width=85, anchor="center")
        self.patient_table.column("name", width=140)
        self.patient_table.column("age", width=55, anchor="center")
        self.patient_table.column("diagnosis", width=170)
        self.patient_table.column("symptoms", width=150)
        self.patient_table.column("vitals", width=170)
        self.patient_table.column("prescription", width=150)
        self.patient_table.column("fee", width=90, anchor="e")
        self.patient_table.column("updated", width=120, anchor="center")

        records_scrollbar = mgui.Scrollbar(
            table_card, orient="horizontal", command=self.patient_table.xview
        )
        self.patient_table.configure(xscrollcommand=records_scrollbar.set)
        self.patient_table.pack(fill="both", expand=True)
        records_scrollbar.pack(fill="x")
        self.patient_table.bind("<<TreeviewSelect>>", self.on_patient_row_select)

        self.refresh_patient_table()

    def on_linked_patient_pick(self, event):
        choice = self.rec_link_combo.get()
        uname, full_name, dob = self.linked_user_map.get(choice, ("", "", ""))
        if uname:
            self.rec_name_entry.delete(0, gui.END)
            self.rec_name_entry.insert(0, full_name)
            try:
                birth = datetime.strptime(dob, "%Y-%m-%d")
                today = datetime.today()
                age = today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
                self.rec_age_entry.delete(0, gui.END)
                self.rec_age_entry.insert(0, str(max(age, 0)))
            except ValueError:
                pass

    def validate_patient_inputs(self):
        name = self.rec_name_entry.get().strip()
        age_str = self.rec_age_entry.get().strip()
        diagnosis = self.rec_diagnosis_entry.get().strip()
        symptoms = self.rec_symptoms_entry.get().strip()
        prescription = self.rec_prescription_entry.get().strip()
        bp = self.rec_bp_entry.get().strip()
        temp = self.rec_temp_entry.get().strip()
        status = self.rec_status_combo.get().strip()
        other_vitals = self.rec_other_vitals_entry.get().strip()
        fee_str = self.rec_fee_entry.get().strip() or "0"
        vitals_parts = []
        if status:
            vitals_parts.append(f"Status: {status}")
        if bp:
            vitals_parts.append(f"BP: {bp}")
        if temp:
            if not temp.endswith("°C") and not temp.lower().endswith("c"):
                temp += "°C"
            vitals_parts.append(f"Temp: {temp}")
        if other_vitals:
            vitals_parts.append(other_vitals)
        vitals = " | ".join(vitals_parts)

        if not name or not age_str or not any(
            (diagnosis, symptoms, prescription, bp, temp, status, other_vitals)
        ):
            messagebox.showerror(
                "Missing info",
                "Please fill in Patient Name, Age, and at least one medical information field.",
            )
            return None

        if not all(char.isalpha() or char in " .-'" for char in name):
            messagebox.showerror("Invalid name", "Name must contain letters, spaces, hyphens, apostrophes, or periods only.")
            return None

        try:
            age = int(age_str)
            if age < 0 or age > 150:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid age", "Please enter a valid whole number age (0 - 150).")
            return None

        try:
            fee = float(fee_str)
            if fee < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid fee", "Please enter a valid positive number for Fee.")
            return None

        choice = self.rec_link_combo.get()
        linked_username = self.linked_user_map.get(choice, ("", "", ""))[0]
        return (
            name.title(),
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            linked_username,
        )

    def create_patient_record(self):
        validated = self.validate_patient_inputs()
        if not validated:
            return
        name, age, diagnosis, symptoms, vitals, prescription, fee, linked_username = validated

        try:
            new_id = patient_db.add_patient(
                name,
                age,
                fee=fee,
                patient_username=linked_username,
                diagnosis=diagnosis,
                symptoms=symptoms,
                vitals=vitals,
                prescription=prescription,
            )
        except sqlite3.Error as err:
            messagebox.showerror("Database error", str(err))
            return

        messagebox.showinfo("Record Added", f"Saved Patient Record P{new_id:04d} for {name}.")
        self.clear_patient_form()
        self.refresh_patient_table()

    def update_patient_record(self):
        if self.selected_patient_id is None:
            messagebox.showwarning("No selection", "Please select a patient record from the table first.")
            return

        validated = self.validate_patient_inputs()
        if not validated:
            return
        name, age, diagnosis, symptoms, vitals, prescription, fee, linked_username = validated

        try:
            patient_db.update_patient(
                self.selected_patient_id,
                name,
                age,
                fee=fee,
                patient_username=linked_username,
                diagnosis=diagnosis,
                symptoms=symptoms,
                vitals=vitals,
                prescription=prescription,
            )
        except sqlite3.Error as err:
            messagebox.showerror("Database error", str(err))
            return

        messagebox.showinfo("Record Updated", f"Updated Patient Record P{self.selected_patient_id:04d}.")
        self.clear_patient_form()
        self.refresh_patient_table()

    def delete_patient_record(self):
        if self.selected_patient_id is None:
            messagebox.showwarning("No selection", "Please select a patient record from the table first.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete record P{self.selected_patient_id:04d}?"
        )
        if not confirm:
            return

        try:
            patient_db.delete_patient(self.selected_patient_id)
        except sqlite3.Error as err:
            messagebox.showerror("Database error", str(err))
            return

        messagebox.showinfo("Deleted", f"Deleted Patient Record P{self.selected_patient_id:04d}.")
        self.clear_patient_form()
        self.refresh_patient_table()

    def clear_patient_form(self):
        self.selected_patient_id = None
        self.rec_id_label.config(text="NEW RECORD")
        self.rec_link_combo.set("None (Walk-in)")
        self.rec_name_entry.delete(0, gui.END)
        self.rec_age_entry.delete(0, gui.END)
        self.rec_diagnosis_entry.delete(0, gui.END)
        self.rec_symptoms_entry.delete(0, gui.END)
        self.rec_prescription_entry.delete(0, gui.END)
        self.rec_bp_entry.delete(0, gui.END)
        self.rec_temp_entry.delete(0, gui.END)
        self.rec_status_combo.set("")
        self.rec_other_vitals_entry.delete(0, gui.END)
        self.rec_fee_entry.delete(0, gui.END)
        self.rec_fee_entry.insert(0, "500.00")

    def refresh_patient_table(self):
        if not hasattr(self, "patient_table") or not self.patient_table.winfo_exists():
            return
        for row in self.patient_table.get_children():
            self.patient_table.delete(row)

        search = self.rec_search_entry.get().strip() if hasattr(self, "rec_search_entry") else ""
        self.records_cache = {}
        for (
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            linked_user,
            updated,
        ) in patient_db.get_all_patients(search):
            code = f"P{pid:04d}"
            self.records_cache[code] = (
                pid,
                name,
                age,
                diagnosis,
                symptoms,
                vitals,
                prescription,
                fee,
                linked_user,
            )
            self.patient_table.insert(
                "",
                "end",
                values=(
                    code,
                    name,
                    age,
                    diagnosis,
                    symptoms,
                    vitals,
                    prescription,
                    f"{fee:,.2f}",
                    updated,
                ),
            )

    def on_patient_row_select(self, event):
        selected = self.patient_table.selection()
        if not selected:
            return
        code = self.patient_table.item(selected[0], "values")[0]
        record = self.records_cache.get(code)
        if not record:
            return

        (
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            linked_user,
        ) = record
        self.selected_patient_id = pid
        self.rec_id_label.config(text=code)

        self.rec_name_entry.delete(0, gui.END)
        self.rec_name_entry.insert(0, name)

        self.rec_age_entry.delete(0, gui.END)
        self.rec_age_entry.insert(0, str(age))

        details = (diagnosis, symptoms, vitals, prescription)
        for entry, value in (
            (self.rec_diagnosis_entry, details[0]),
            (self.rec_symptoms_entry, details[1]),
            (self.rec_prescription_entry, details[3]),
        ):
            entry.delete(0, gui.END)
            entry.insert(0, value)

        self.rec_bp_entry.delete(0, gui.END)
        self.rec_temp_entry.delete(0, gui.END)
        self.rec_status_combo.set("")
        other_vitals = []
        for item in details[2].split("|"):
            label, separator, value = item.partition(":")
            if not separator:
                if item.strip():
                    other_vitals.append(item.strip())
                continue
            label = label.strip().lower()
            value = value.strip()
            if label == "status":
                self.rec_status_combo.set(value)
            elif label == "bp":
                self.rec_bp_entry.insert(0, value)
            elif label in ("temp", "temperature"):
                if value.endswith("°C"):
                    value = value[:-2].strip()
                elif value.lower().endswith("c"):
                    value = value[:-1].strip()
                self.rec_temp_entry.insert(0, value)
            else:
                other_vitals.append(item.strip())
        self.rec_other_vitals_entry.delete(0, gui.END)
        self.rec_other_vitals_entry.insert(0, " | ".join(other_vitals))

        self.rec_fee_entry.delete(0, gui.END)
        self.rec_fee_entry.insert(0, f"{fee:.2f}")

        matched_label = "None (Walk-in)"
        for label, (uname, _, _) in self.linked_user_map.items():
            if uname and uname == linked_user:
                matched_label = label
                break
        self.rec_link_combo.set(matched_label)

    def export_records_txt(self):
        try:
            filepath, count = patient_db.export_all_records_to_txt()
            messagebox.showinfo(
                "Export Complete",
                f"Exported {count} record(s) using Python file handling to:\n{filepath}"
            )
        except OSError as err:
            messagebox.showerror("File error", str(err))

    # =========================================================
    # EMPLOYEE SCREEN 2: MANAGE USER ROLES (PROMOTE PATIENT -> EMPLOYEE)
    # =========================================================
    def show_manage_roles(self):
        self.clear_content()

        gui.Label(
            self.content_area,
            text="Manage User Roles",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(20, 0))

        gui.Label(
            self.content_area,
            text="Promote registered Patient accounts to Employee staff or change roles",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 16))

        card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=18,
            pady=16,
        )
        card.pack(fill="both", expand=True, padx=24, pady=(0, 20))

        cols = ("id", "username", "full_name", "dob", "address", "role")
        self.users_table = mgui.Treeview(
            card, columns=cols, show="headings", style="Clinic.Treeview", height=11
        )
        self.users_table.heading("id", text="ID")
        self.users_table.heading("username", text="Username")
        self.users_table.heading("full_name", text="Full Name")
        self.users_table.heading("dob", text="Date of Birth")
        self.users_table.heading("address", text="Address")
        self.users_table.heading("role", text="Current Role")

        self.users_table.column("id", width=50, anchor="center")
        self.users_table.column("username", width=120)
        self.users_table.column("full_name", width=180)
        self.users_table.column("dob", width=100, anchor="center")
        self.users_table.column("address", width=210)
        self.users_table.column("role", width=100, anchor="center")
        self.users_table.pack(fill="both", expand=True, pady=(0, 12))

        btn_row = gui.Frame(card, bg="#26332c")
        btn_row.pack(fill="x")

        gui.Button(
            btn_row,
            text="Promote to Employee",
            bg="#3d6b52",
            fg="#ffffff",
            activebackground="#4d8265",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=lambda: self.change_selected_user_role("Employee"),
        ).pack(side="left", padx=(0, 10))

        gui.Button(
            btn_row,
            text="Set as Patient",
            bg="#4a5850",
            fg="#ffffff",
            activebackground="#5c6c63",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=lambda: self.change_selected_user_role("Patient"),
        ).pack(side="left")

        self.refresh_users_table()

    def refresh_users_table(self):
        for row in self.users_table.get_children():
            self.users_table.delete(row)
        for uid, uname, fn, mn, ln, dob, addr, role in patient_db.get_all_users():
            full_name = f"{fn} {mn} {ln}".strip()
            self.users_table.insert("", "end", values=(uid, uname, full_name, dob, addr, role))

    def change_selected_user_role(self, new_role):
        selected = self.users_table.selection()
        if not selected:
            messagebox.showwarning("No selection", "Please select a user account from the list first.")
            return

        values = self.users_table.item(selected[0], "values")
        username = values[1]
        current_role = values[5]

        if username == "admin" and new_role != "Employee":
            messagebox.showerror("Protected Account", "The default admin account must remain an Employee.")
            return

        if username == self.current_user and new_role != "Employee":
            messagebox.showerror("Action Blocked", "You cannot remove your own Employee role while signed in.")
            return

        if current_role == new_role:
            messagebox.showinfo("No Change", f"{username} already has the {new_role} role.")
            return

        patient_db.update_user_role(username, new_role)
        messagebox.showinfo("Role Updated", f"{username} is now set to {new_role}.")
        self.refresh_users_table()


    def show_print_receipt(self):
        self.clear_content()

        gui.Label(
            self.content_area,
            text="Print Clinic Receipt",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(20, 0))

        gui.Label(
            self.content_area,
            text="Generate and save official patient billing receipts (.txt file)",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 16))

        card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=20,
            pady=18,
        )
        card.pack(fill="both", expand=True, padx=24, pady=(0, 20))

        records = patient_db.get_all_patients()
        self.receipt_map = {}
        options = []
        for (
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            linked_user,
            updated,
        ) in records:
            label = f"P{pid:04d} - {name} (PHP {fee:,.2f})"
            self.receipt_map[label] = (
                pid,
                name,
                age,
                diagnosis,
                symptoms,
                vitals,
                prescription,
                fee,
            )
            options.append(label)

        top_row = gui.Frame(card, bg="#26332c")
        top_row.pack(fill="x", pady=(0, 12))

        self.rcp_combo = mgui.Combobox(top_row, values=options, state="readonly", width=42)
        self.rcp_combo.pack(side="left", padx=(0, 10))
        self.rcp_combo.bind("<<ComboboxSelected>>", self.preview_employee_receipt)

        gui.Button(
            top_row,
            text="Generate & Save Receipt (.txt)",
            bg="#3d6b52",
            fg="#ffffff",
            activebackground="#4d8265",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=5,
            command=self.generate_employee_receipt,
        ).pack(side="left")

        self.receipt_preview = gui.Text(
            card,
            bg="#1b2620",
            fg="#e2ece6",
            font=("Consolas", 10),
            relief="flat",
            padx=14,
            pady=12,
            height=15,
        )
        self.receipt_preview.pack(fill="both", expand=True)

        if options:
            self.rcp_combo.set(options[0])
            self.preview_employee_receipt()
        else:
            self.receipt_preview.insert("1.0", "No patient records available yet. Add a patient record first.")

    def preview_employee_receipt(self, event=None):
        rec = self.receipt_map.get(self.rcp_combo.get())
        if not rec:
            return

        pid, name, age, diagnosis, symptoms, vitals, prescription, fee = rec
        content = patient_db.build_receipt_text(
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            self.current_user,
        )
        self.receipt_preview.delete("1.0", gui.END)
        self.receipt_preview.insert("1.0", content)

    def generate_employee_receipt(self):
        rec = self.receipt_map.get(self.rcp_combo.get())
        if not rec:
            messagebox.showwarning("No record", "Please select a patient record first.")
            return

        pid, name, age, diagnosis, symptoms, vitals, prescription, fee = rec
        try:
            filepath, content = patient_db.save_receipt_to_file(
                pid,
                name,
                age,
                diagnosis,
                symptoms,
                vitals,
                prescription,
                fee,
                self.current_user,
            )
        except OSError as err:
            messagebox.showerror("File error", str(err))
            return

        self.receipt_preview.delete("1.0", gui.END)
        self.receipt_preview.insert("1.0", content)
        messagebox.showinfo("Receipt Saved", f"Receipt saved to file:\n{filepath}")



    def show_patient_window(self):
        self.clear_container()
        self.center_window(940, 620)
        self.resizable(True, True)
        self.title("Hospital ni Archei - Patient Portal")
        self.container.config(bg="#16221c")
        self.setup_table_style()

        top_bar = gui.Frame(self.container, bg="#1f2d26", height=50)
        top_bar.pack(fill="x")
        top_bar.pack_propagate(False)

        gui.Button(
            top_bar,
            text="☰ Menu",
            bg="#36473e",
            fg="#ffffff",
            activebackground="#4a5850",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=12,
            command=self.toggle_menu,
        ).pack(side="left", padx=12, pady=9)

        gui.Label(
            top_bar,
            text="Hospital ni Archei  |  Patient Portal",
            bg="#1f2d26",
            fg="#ffffff",
            font=("Arial", 12, "bold"),
        ).pack(side="left", padx=4)

        gui.Label(
            top_bar,
            text=f"Patient: {self.current_user}",
            bg="#1f2d26",
            fg="#cbd5cf",
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=16)

        body = gui.Frame(self.container, bg="#16221c")
        body.pack(fill="both", expand=True)

        self.menu_panel = gui.Frame(
            body,
            width=0,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
        )
        self.menu_panel.pack(side="left", fill="y")
        self.menu_panel.pack_propagate(False)

        self.content_area = self.create_nature_canvas(body)
        self.content_area.pack(side="left", fill="both", expand=True)

        self.menu_open = True
        self.menu_width = 0
        self.target_menu_width = 210
        self.build_patient_menu()
        self.animate_menu_step()
        self.show_patient_dashboard()

    def build_patient_menu(self):
        gui.Label(
            self.menu_panel,
            text="PATIENT MENU",
            bg="#26332c",
            fg="#8ab39e",
            font=("Arial", 9, "bold"),
        ).pack(anchor="w", padx=16, pady=(16, 10))

        patient_items = [
            ("My Dashboard", self.show_patient_dashboard),
            ("My Health Status", self.show_patient_health),
            ("My Appointments", self.show_patient_appointments),
            ("My Receipt", self.show_patient_receipt),
        ]

        for label, action in patient_items:
            gui.Button(
                self.menu_panel,
                text=label,
                anchor="w",
                padx=14,
                bg="#36473e",
                fg="#ffffff",
                activebackground="#4a5850",
                activeforeground="#ffffff",
                relief="flat",
                font=("Arial", 10),
                command=action,
            ).pack(fill="x", padx=12, pady=4, ipady=5)

        gui.Button(
            self.menu_panel,
            text="Sign Out",
            anchor="w",
            padx=14,
            bg="#4a2c2c",
            fg="#ffffff",
            activebackground="#633a3a",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            command=self.show_login,
        ).pack(side="bottom", fill="x", padx=12, pady=14, ipady=5)

    def show_patient_dashboard(self):
        self.clear_content()
        profile = patient_db.get_user_profile(self.current_user) or (
            "Patient", "", "User", "N/A", "N/A", "Patient"
        )
        first_name, middle_name, last_name, dob, address, role = profile
        full_name = f"{first_name} {middle_name} {last_name}".strip()
        my_records = patient_db.get_patient_records_for_user(self.current_user, full_name)

        gui.Label(
            self.content_area,
            text="Patient Dashboard",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(20, 0))

        gui.Label(
            self.content_area,
            text=f"Welcome back, {first_name}!",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 16))

        info_card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=22,
            pady=18,
        )
        info_card.pack(fill="x", padx=24, pady=(0, 16))

        gui.Label(
            info_card,
            text="My Personal Information",
            bg="#26332c",
            fg="#ffffff",
            font=("Arial", 13, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        details = [
            ("Full Name:", full_name),
            ("Username:", self.current_user),
            ("Date of Birth:", dob),
            ("Home Address:", address),
            ("Account Type:", role),
            ("Clinic Records:", f"{len(my_records)} record(s) on file"),
        ]

        for label, val in details:
            row = gui.Frame(info_card, bg="#26332c")
            row.pack(fill="x", pady=3)
            gui.Label(
                row, text=label, width=16, anchor="w",
                bg="#26332c", fg="#8ab39e", font=("Arial", 10, "bold")
            ).pack(side="left")
            gui.Label(
                row, text=val, anchor="w",
                bg="#26332c", fg="#ffffff", font=("Arial", 10)
            ).pack(side="left")

        clinic_card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=22,
            pady=16,
        )
        clinic_card.pack(fill="x", padx=24)

        gui.Label(
            clinic_card,
            text="Patient Services & Clinic Info",
            bg="#26332c",
            fg="#ffffff",
            font=("Arial", 13, "bold"),
        ).pack(anchor="w", pady=(0, 6))

        gui.Label(
            clinic_card,
            text="Clinic Hours: Monday – Saturday, 8:00 AM – 5:00 PM",
            bg="#26332c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", pady=(0, 12))

        btn_row = gui.Frame(clinic_card, bg="#26332c")
        btn_row.pack(anchor="w")

        gui.Button(
            btn_row,
            text="View My Health Status",
            bg="#4a5850",
            fg="#ffffff",
            activebackground="#5c6c63",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=self.show_patient_health,
        ).pack(side="left", padx=(0, 10))

        gui.Button(
            btn_row,
            text="View My Receipt",
            bg="#36473e",
            fg="#ffffff",
            activebackground="#4a5850",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=self.show_patient_receipt,
        ).pack(side="left")

    def show_patient_health(self):
        self.clear_content()
        profile = patient_db.get_user_profile(self.current_user) or (
            "Patient", "", "User", "N/A", "N/A", "Patient"
        )
        full_name = f"{profile[0]} {profile[1]} {profile[2]}".strip()
        records = patient_db.get_patient_records_for_user(self.current_user, full_name)

        gui.Label(
            self.content_area,
            text="My Health Status",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(20, 0))

        gui.Label(
            self.content_area,
            text="Your official clinic checkup results, vitals, and diagnosis notes",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 16))

        card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=18,
            pady=16,
        )
        card.pack(fill="both", expand=True, padx=24, pady=(0, 20))

        if not records:
            gui.Label(
                card,
                text="No medical records have been posted to your account yet.",
                bg="#26332c",
                fg="#cbd5cf",
                font=("Arial", 11),
            ).pack(anchor="w", pady=10)
            return

        cols = ("id", "age", "diagnosis", "symptoms", "vitals", "prescription", "updated")
        tree = mgui.Treeview(card, columns=cols, show="headings", style="Clinic.Treeview", height=10)
        tree.heading("id", text="Record ID")
        tree.heading("age", text="Age")
        tree.heading("diagnosis", text="Diagnosis")
        tree.heading("symptoms", text="Symptoms")
        tree.heading("vitals", text="Vitals")
        tree.heading("prescription", text="Prescription")
        tree.heading("updated", text="Date Recorded")

        tree.column("id", width=100, anchor="center")
        tree.column("age", width=70, anchor="center")
        tree.column("diagnosis", width=180)
        tree.column("symptoms", width=160)
        tree.column("vitals", width=150)
        tree.column("prescription", width=170)
        tree.column("updated", width=140, anchor="center")
        scrollbar = mgui.Scrollbar(card, orient="horizontal", command=tree.xview)
        tree.configure(xscrollcommand=scrollbar.set)
        tree.pack(fill="both", expand=True)
        scrollbar.pack(fill="x")

        for (
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            updated,
        ) in records:
            tree.insert(
                "",
                "end",
                values=(
                    f"P{pid:04d}",
                    age,
                    diagnosis,
                    symptoms,
                    vitals,
                    prescription,
                    updated,
                ),
            )

    def show_patient_appointments(self):
        self.clear_content()
        profile = patient_db.get_user_profile(self.current_user) or (
            "Patient", "", "User", "2000-01-01", "N/A", "Patient"
        )
        full_name = f"{profile[0]} {profile[1]} {profile[2]}".strip()

        gui.Label(
            self.content_area,
            text="My Appointments",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(20, 0))

        gui.Label(
            self.content_area,
            text="Request a clinic checkup or follow-up consultation",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 16))

        card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=22,
            pady=18,
        )
        card.pack(fill="x", padx=24)

        gui.Label(card, text="Reason for Visit / Symptoms", bg="#26332c", fg="#8ab39e", font=("Arial", 9, "bold")).pack(anchor="w")
        self.appt_reason_entry = gui.Entry(card, bg="#36473e", fg="#ffffff", insertbackground="#ffffff", relief="flat", font=("Arial", 10))
        self.appt_reason_entry.pack(fill="x", ipady=6, pady=(4, 12))

        gui.Label(card, text="Preferred Date (YYYY-MM-DD)", bg="#26332c", fg="#8ab39e", font=("Arial", 9, "bold")).pack(anchor="w")
        self.appt_date_entry = gui.Entry(card, width=24, bg="#36473e", fg="#ffffff", insertbackground="#ffffff", relief="flat", font=("Arial", 10))
        self.appt_date_entry.pack(anchor="w", ipady=6, pady=(4, 14))
        self.appt_date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        def submit_appt():
            reason = self.appt_reason_entry.get().strip()
            appt_date = self.appt_date_entry.get().strip()
            if not reason or not appt_date:
                messagebox.showerror("Missing info", "Please enter both your reason for visit and preferred date.")
                return
            try:
                datetime.strptime(appt_date, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Invalid date", "Please enter date as YYYY-MM-DD.")
                return

            try:
                birth = datetime.strptime(profile[3], "%Y-%m-%d")
                today = datetime.today()
                age = max(0, today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day)))
            except ValueError:
                age = 0

            patient_db.add_patient(
                full_name,
                age,
                fee=0.0,
                patient_username=self.current_user,
                diagnosis=f"Appointment Request ({appt_date}): {reason}",
            )
            messagebox.showinfo("Appointment Submitted", f"Your checkup request for {appt_date} has been logged.")
            self.appt_reason_entry.delete(0, gui.END)

        gui.Button(
            card,
            text="Book Clinic Appointment",
            bg="#3d6b52",
            fg="#ffffff",
            activebackground="#4d8265",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=16,
            pady=6,
            command=submit_appt,
        ).pack(anchor="w")

    def show_patient_receipt(self):
        self.clear_content()
        profile = patient_db.get_user_profile(self.current_user) or (
            "Patient", "", "User", "N/A", "N/A", "Patient"
        )
        full_name = f"{profile[0]} {profile[1]} {profile[2]}".strip()
        records = patient_db.get_patient_records_for_user(self.current_user, full_name)

        gui.Label(
            self.content_area,
            text="My Clinic Receipts",
            bg="#16221c",
            fg="#ffffff",
            font=("Arial", 20, "bold"),
        ).pack(anchor="w", padx=24, pady=(20, 0))

        gui.Label(
            self.content_area,
            text="View and save a copy of your official clinic receipt",
            bg="#16221c",
            fg="#cbd5cf",
            font=("Arial", 10),
        ).pack(anchor="w", padx=24, pady=(2, 16))

        card = gui.Frame(
            self.content_area,
            bg="#26332c",
            highlightbackground="#8ab39e",
            highlightthickness=1,
            padx=20,
            pady=18,
        )
        card.pack(fill="both", expand=True, padx=24, pady=(0, 20))

        if not records:
            gui.Label(
                card,
                text="No billing receipts found for your account yet.",
                bg="#26332c",
                fg="#cbd5cf",
                font=("Arial", 11),
            ).pack(anchor="w", pady=10)
            return

        (
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            updated,
        ) = records[0]
        content = patient_db.build_receipt_text(
            pid,
            name,
            age,
            diagnosis,
            symptoms,
            vitals,
            prescription,
            fee,
            "Clinic Billing Desk",
        )

        box = gui.Text(
            card,
            bg="#1b2620",
            fg="#e2ece6",
            font=("Consolas", 10),
            relief="flat",
            padx=14,
            pady=12,
            height=14,
        )
        box.pack(fill="both", expand=True, pady=(0, 12))
        box.insert("1.0", content)
        box.config(state="disabled")

        gui.Button(
            card,
            text="Download / Save Copy (.txt)",
            bg="#3d6b52",
            fg="#ffffff",
            activebackground="#4d8265",
            activeforeground="#ffffff",
            relief="flat",
            font=("Arial", 10, "bold"),
            padx=14,
            pady=6,
            command=lambda: self.save_patient_receipt_copy(
                pid,
                name,
                age,
                diagnosis,
                symptoms,
                vitals,
                prescription,
                fee,
            ),
        ).pack(anchor="w")

    def save_patient_receipt_copy(
        self,
        patient_id,
        name,
        age,
        diagnosis,
        symptoms,
        vitals,
        prescription,
        fee,
    ):
        try:
            filepath, _ = patient_db.save_receipt_to_file(
                patient_id,
                name,
                age,
                diagnosis,
                symptoms,
                vitals,
                prescription,
                fee,
                "Clinic Billing Desk",
            )
        except OSError as err:
            messagebox.showerror("File error", str(err))
            return
        messagebox.showinfo("Saved", f"Receipt copy saved to:\n{filepath}")

    def toggle_menu(self):
        self.menu_open = not self.menu_open
        default_w = 220 if self.current_role == "Employee" else 210
        self.target_menu_width = default_w if self.menu_open else 0
        self.animate_menu_step()

    def animate_menu_step(self):
        if not self.menu_panel.winfo_exists():
            return

        if self.menu_width < self.target_menu_width:
            self.menu_width = min(self.menu_width + 25, self.target_menu_width)
            self.menu_panel.config(width=self.menu_width)
            self.after(12, self.animate_menu_step)
        elif self.menu_width > self.target_menu_width:
            self.menu_width = max(self.menu_width - 25, self.target_menu_width)
            self.menu_panel.config(width=self.menu_width)
            self.after(12, self.animate_menu_step)

    def clear_content(self):
        for widget in self.content_area.winfo_children():
            widget.destroy()


#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~#
#MAIN
    def __init__(self):
        super().__init__()
        patient_db.init_db()

        self.container = gui.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.current_role = None
        self.current_user = None

        self.show_login()



#=====================================================================================================#
#Redundant/later use
    """def save_patient(self):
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
"""




        
if __name__ == "__main__":
    app = Main()
    
    app.mainloop()