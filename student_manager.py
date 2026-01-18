import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class StudentSMS:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("800x500")
        
        # Data Persistence File
        self.filename = "students.json"
        self.students = {}
        self.load_data()

        # UI Variables
        self.var_id = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_dept = tk.StringVar()
        self.search_var = tk.StringVar()

        # Layout Setup
        self.setup_ui()
        self.refresh_table()

    def setup_ui(self):
        # === Title Frame ===
        title_frame = tk.Frame(self.root, bg="#2c3e50")
        title_frame.pack(side=tk.TOP, fill=tk.X)
        title_label = tk.Label(title_frame, text="Student Management System", font=("Arial", 20, "bold"), bg="#2c3e50", fg="white")
        title_label.pack(pady=10)

        # === Content Frame ===
        content_frame = tk.Frame(self.root)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # --- Left Side: Input Fields ---
        input_frame = tk.LabelFrame(content_frame, text="Manage Student", font=("Arial", 12, "bold"), padx=10, pady=10)
        input_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5)

        tk.Label(input_frame, text="Student ID:", font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=5)
        tk.Entry(input_frame, textvariable=self.var_id, font=("Arial", 10)).grid(row=0, column=1, pady=5)

        tk.Label(input_frame, text="Name:", font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=5)
        tk.Entry(input_frame, textvariable=self.var_name, font=("Arial", 10)).grid(row=1, column=1, pady=5)

        tk.Label(input_frame, text="Department:", font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=5)
        tk.Entry(input_frame, textvariable=self.var_dept, font=("Arial", 10)).grid(row=2, column=1, pady=5)

        # Buttons
        btn_frame = tk.Frame(input_frame)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=20)

        tk.Button(btn_frame, text="Add", command=self.add_student, width=10, bg="#27ae60", fg="white").grid(row=0, column=0, padx=2, pady=2)
        tk.Button(btn_frame, text="Update", command=self.update_student, width=10, bg="#f39c12", fg="white").grid(row=0, column=1, padx=2, pady=2)
        tk.Button(btn_frame, text="Delete", command=self.delete_student, width=10, bg="#c0392b", fg="white").grid(row=1, column=0, padx=2, pady=2)
        tk.Button(btn_frame, text="Clear", command=self.clear_inputs, width=10, bg="#7f8c8d", fg="white").grid(row=1, column=1, padx=2, pady=2)

        # --- Right Side: Treeview (Table) ---
        table_frame = tk.LabelFrame(content_frame, text="Student Records", font=("Arial", 12, "bold"), padx=10, pady=10)
        table_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)

        # Search Bar
        search_frame = tk.Frame(table_frame)
        search_frame.pack(fill=tk.X, pady=5)
        tk.Label(search_frame, text="Search by Name/ID:").pack(side=tk.LEFT, padx=5)
        tk.Entry(search_frame, textvariable=self.search_var).pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Search", command=self.search_student).pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Show All", command=self.refresh_table).pack(side=tk.LEFT, padx=5)

        # Scrollbar
        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.tree = ttk.Treeview(table_frame, columns=("ID", "Name", "Department"), show="headings", yscrollcommand=scroll_y.set)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_y.config(command=self.tree.yview)

        self.tree.heading("ID", text="Student ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Department", text="Department")

        self.tree.column("ID", width=100)
        self.tree.column("Name", width=200)
        self.tree.column("Department", width=150)

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<ButtonRelease-1>", self.fill_inputs_from_table)

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.students = json.load(f)
            except Exception as e:
                messagebox.showerror("Error", f"Could not load data: {e}")
        else:
            self.students = {}

    def save_data(self):
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.students, f, indent=4)
        except Exception as e:
            messagebox.showerror("Error", f"Could not save data: {e}")

    def add_student(self):
        s_id = self.var_id.get().strip()
        name = self.var_name.get().strip()
        dept = self.var_dept.get().strip()

        if not s_id or not name or not dept:
            messagebox.showerror("Error", "All fields are required!")
            return

        if s_id in self.students:
            messagebox.showerror("Error", "Student ID already exists!")
            return

        self.students[s_id] = {"name": name, "department": dept}
        self.save_data()
        self.refresh_table()
        self.clear_inputs()
        messagebox.showinfo("Success", "Student Added Successfully")

    def update_student(self):
        s_id = self.var_id.get().strip()
        name = self.var_name.get().strip()
        dept = self.var_dept.get().strip()

        if not s_id: # ID is key, must be present
             messagebox.showerror("Error", "Please select a student to update.")
             return

        if s_id not in self.students:
            messagebox.showerror("Error", "Student ID not found. You cannot change the ID.")
            return
        
        self.students[s_id] = {"name": name, "department": dept}
        self.save_data()
        self.refresh_table()
        self.clear_inputs()
        messagebox.showinfo("Success", "Student Updated Successfully")

    def delete_student(self):
        s_id = self.var_id.get().strip()
        if not s_id:
             messagebox.showerror("Error", "Please select a student to delete.")
             return

        if s_id in self.students:
            confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Student {s_id}?")
            if confirm:
                del self.students[s_id]
                self.save_data()
                self.refresh_table()
                self.clear_inputs()
                messagebox.showinfo("Success", "Student Deleted Successfully")
        else:
            messagebox.showerror("Error", "Student ID not found.")

    def clear_inputs(self):
        self.var_id.set("")
        self.var_name.set("")
        self.var_dept.set("")
        self.search_var.set("")

    def refresh_table(self):
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Insert new items
        for s_id, data in self.students.items():
            self.tree.insert("", tk.END, values=(s_id, data['name'], data['department']))

    def search_student(self):
        query = self.search_var.get().lower()
        if not query:
            return

        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Search and Insert
        for s_id, data in self.students.items():
            if query in s_id.lower() or query in data['name'].lower():
                 self.tree.insert("", tk.END, values=(s_id, data['name'], data['department']))

    def fill_inputs_from_table(self, event):
        selected_item = self.tree.focus()
        if not selected_item:
            return
        
        data = self.tree.item(selected_item)['values']
        # data is a tuple/list like (101, 'Name', 'Dept')
        # Note: Tkinter might return values as strings or ints depending on input
        if data:
            self.var_id.set(str(data[0]))
            self.var_name.set(data[1])
            self.var_dept.set(data[2])

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentSMS(root)
    root.mainloop()
