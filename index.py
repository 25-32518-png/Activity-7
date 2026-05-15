import tkinter as tk
from tkinter import messagebox, scrolledtext


class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("750x650")

        self.students = []

        self.build_gui()

    # ---------- GUI ----------
    def build_gui(self):
        tk.Label(self.root, text="Student Management System",
                 font=("Arial", 18, "bold"), fg="green").pack(pady=10)

        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)

        self.labels = ["Name", "Student ID", "Email", "Phone",
                       "Course", "Year", "GPA", "Status"]

        self.entries = []

        for i, label in enumerate(self.labels):
            tk.Label(form_frame, text=label + ":", width=15, anchor="w").grid(
                row=i, column=0, padx=10, pady=5)

            entry = tk.Entry(form_frame, width=35)
            entry.grid(row=i, column=1, padx=10, pady=5)
            self.entries.append(entry)

        # Insert position
        tk.Label(form_frame, text="Insert Position:", width=15, anchor="w").grid(
            row=len(self.labels), column=0, padx=10, pady=5)

        self.position_entry = tk.Entry(form_frame, width=35)
        self.position_entry.grid(row=len(self.labels), column=1, padx=10, pady=5)

        # Buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15)

        tk.Button(button_frame, text="Add Student", bg="green", fg="white",
                  command=self.add_student).grid(row=0, column=0, padx=10)

        tk.Button(button_frame, text="Insert Student", bg="purple", fg="white",
                  command=self.insert_student).grid(row=0, column=1, padx=10)

        tk.Button(button_frame, text="Remove by ID", bg="red", fg="white",
                  command=self.remove_student).grid(row=0, column=2, padx=10)

        tk.Button(button_frame, text="Clear Fields", bg="blue", fg="white",
                  command=self.clear_fields).grid(row=0, column=3, padx=10)

        # Display
        tk.Label(self.root, text="Student List",
                 font=("Arial", 12, "bold")).pack(pady=5)

        self.text_area = scrolledtext.ScrolledText(self.root, width=90, height=20)
        self.text_area.pack(pady=10)

        # Status bar
        self.status_bar = tk.Label(self.root, text="Total Students: 0",
                                  bd=1, relief=tk.SUNKEN, anchor="w")
        self.status_bar.pack(fill="x", side="bottom")

    # ---------- Core Functions ----------
    def get_student_data(self):
        try:
            data = [e.get().strip() for e in self.entries]

            if not all(data):
                raise ValueError("All fields are required!")

            # PHONE VALIDATION
            phone = data[3]

            if not phone.isdigit():
                raise ValueError("Phone number must contain digits only")

            if len(phone) != 11:
                raise ValueError("Phone number must be exactly 11 digits")

            # GPA validation
            try:
                gpa = float(data[6])
            except ValueError:
                raise ValueError("GPA must be a number")
            
            if not (0.0 <= gpa <= 4.0):
                raise ValueError("GPA must be between 0.0 and 4.0")

            student = {
                "name": data[0],
                "id": data[1],
                "email": data[2],
                "phone": phone,
                "course": data[4],
                "year": data[5],
                "gpa": gpa,
                "status": data[7]
            }

            return student

        except Exception as e:
            messagebox.showerror("Error", str(e))
            return None

    def add_student(self):
        try:
            student = self.get_student_data()
            if student:
                self.students.append(student)
                self.update_display()
                self.clear_fields()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def insert_student(self):
        try:
            student = self.get_student_data()
            if not student:
                return

            pos = int(self.position_entry.get())

            if pos < 0 or pos > len(self.students):
                raise IndexError("Invalid position")

            self.students.insert(pos, student)
            self.update_display()
            self.clear_fields()

        except ValueError:
            messagebox.showerror("Error", "Position must be a number")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def remove_student(self):
        try:
            student_id = self.entries[1].get().strip()

            if not student_id:
                raise ValueError("Please enter Student ID to remove")

            for s in self.students:
                if s["id"] == student_id:
                    self.students.remove(s)
                    self.update_display()
                    self.clear_fields()
                    return

            raise LookupError("Student not found")

        except Exception as e:
            messagebox.showerror("Error", str(e))
        
    def update_display(self):
        try:
            self.text_area.delete(1.0, tk.END)

            for i, s in enumerate(self.students, 1):
                self.text_area.insert(tk.END, f"{'='*60}\n")
                self.text_area.insert(tk.END, f"Student #{i}\n")
                self.text_area.insert(tk.END, f"{'-'*60}\n")

                for key, value in s.items():
                    self.text_area.insert(tk.END, f"{key.title():15}: {value}\n")

                self.text_area.insert(tk.END, "\n")

            self.status_bar.config(text=f"Total Students: {len(self.students)}")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def clear_fields(self):
        try:
            for e in self.entries:
                e.delete(0, tk.END)
            self.position_entry.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", str(e))


# ---------- Run App ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()