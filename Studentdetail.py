import tkinter as tk
from tkinter import messagebox
import os

root = tk.Tk()

# Setting the window size
root.geometry("600x450")
root.configure(bg='#87CEEB')  # Setting background color to sky blue

# Declaring string variables for storing student details
name_var = tk.StringVar()
roll_var = tk.StringVar()
dob_var = tk.StringVar()
branch_var = tk.StringVar()
contact_var = tk.StringVar()

# Ensure data.txt exists
file_path = "data.txt"
if not os.path.exists(file_path):
    open(file_path, 'w').close()

# Function to get the details and store them
def submit():
    name = name_var.get()
    roll_no = roll_var.get()
    dob = dob_var.get()
    branch = branch_var.get()
    contact = contact_var.get()
    
    try:
        with open(file_path, 'a') as file:
            file.write(f"{name} {roll_no} {dob} {branch} {contact}\n")
            file.flush()
        
        messagebox.showinfo("Success", "Student details saved successfully!")
        
        # Print contents of file to verify
        with open(file_path, 'r') as file:
            print(file.read())
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save details: {e}")
    
    # Clearing input fields after submission
    name_var.set("")
    roll_var.set("")
    dob_var.set("")
    branch_var.set("")
    contact_var.set("")

# Creating a frame with a border
frame = tk.Frame(root, bg='#ffffff', padx=20, pady=20, relief=tk.GROOVE, borderwidth=5)
frame.pack(pady=20)

# Creating labels and entry fields
name_label = tk.Label(frame, text='Username', font=('calibre', 12, 'bold'), bg='#ffffff')
name_entry = tk.Entry(frame, textvariable=name_var, font=('calibre', 12, 'normal'))


roll_label = tk.Label(frame, text='Roll No', font=('calibre', 12, 'bold'), bg='#ffffff')
roll_entry = tk.Entry(frame, textvariable=roll_var, font=('calibre', 12, 'normal'))

dob_label = tk.Label(frame, text='Date of Birth', font=('calibre', 12, 'bold'), bg='#ffffff')
dob_entry = tk.Entry(frame, textvariable=dob_var, font=('calibre', 12, 'normal'))

branch_label = tk.Label(frame, text='Branch', font=('calibre', 12, 'bold'), bg='#ffffff')
branch_entry = tk.Entry(frame, textvariable=branch_var, font=('calibre', 12, 'normal'))

contact_label = tk.Label(frame, text='Contact Number', font=('calibre', 12, 'bold'), bg='#ffffff')
contact_entry = tk.Entry(frame, textvariable=contact_var, font=('calibre', 12, 'normal'))

# Submit button
sub_btn = tk.Button(frame, text='Submit', command=submit, font=('calibre', 12, 'bold'), bg='#32CD32', fg='white')

# Placing elements using grid method inside the frame
name_label.grid(row=0, column=0, padx=10, pady=5)
name_entry.grid(row=0, column=1, padx=10, pady=5)
roll_label.grid(row=2, column=0, padx=10, pady=5)
roll_entry.grid(row=2, column=1, padx=10, pady=5)
dob_label.grid(row=3, column=0, padx=10, pady=5)
dob_entry.grid(row=3, column=1, padx=10, pady=5)
branch_label.grid(row=4, column=0, padx=10, pady=5)
branch_entry.grid(row=4, column=1, padx=10, pady=5)
contact_label.grid(row=5, column=0, padx=10, pady=5)
contact_entry.grid(row=5, column=1, padx=10, pady=5)
sub_btn.grid(row=6, column=1, pady=10)

# Running the GUI
root.mainloop()
