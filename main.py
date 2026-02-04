import tkinter as tk
from tkinter import messagebox
import os

# --- The Logic ---

def load_tasks():
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
            for task in tasks:
                task_list.insert(tk.END, task.strip())

def save_tasks():
    with open("tasks.txt", "w") as file:
        tasks = task_list.get(0, tk.END)
        for task in tasks:
            file.write(task + "\n")

# CHANGE 1: We add 'event=None'.
# This allows the function to work whether triggered by a Button click (no event)
# or an Enter key press (which sends an event).
def add_task(event=None):
    task = task_entry.get()
    if task != "":
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "You must enter a task.")

def delete_task():
    try:
        task_index = task_list.curselection()[0]
        task_list.delete(task_index)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Please select a task to delete.")

# --- UI Setup ---

root = tk.Tk()
root.title("My Python To-Do App")
root.geometry("400x450")

# CHANGE 2: We bind the 'Return' (Enter) key to the add_task function
root.bind('<Return>', add_task)

# Input
task_entry = tk.Entry(root, width=30, font=("Arial", 14))
task_entry.pack(pady=20)

# Buttons
# Note: We don't pass arguments to command=... here
add_button = tk.Button(root, text="Add Task", width=20, command=add_task)
add_button.pack(pady=5)

# Listbox
task_list = tk.Listbox(root, width=40, height=10, font=("Arial", 12))
task_list.pack(pady=20)

delete_button = tk.Button(root, text="Delete Task", bg="#ff6b6b", width=20, command=delete_task)
delete_button.pack(pady=5)

load_tasks()
root.mainloop()