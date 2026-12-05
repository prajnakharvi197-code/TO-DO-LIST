import tkinter as tk
from tkinter import messagebox, simpledialog
import os

TASK_FILE = "tasks.txt"


# Load tasks from file
def load_tasks():
    tasks = []

    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as file:
            for line in file:
                task = line.strip()

                if task:
                    tasks.append(task)

    return tasks


# Save tasks to file
def save_tasks():
    with open(TASK_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")


# Add a new task
def add_task():
    task = task_entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return

    tasks.append(task)
    task_listbox.insert(tk.END, task)

    task_entry.delete(0, tk.END)
    save_tasks()


# Delete selected task
def delete_task():
    selected = task_listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a task.")
        return

    index = selected[0]

    task_listbox.delete(index)
    tasks.pop(index)

    save_tasks()


# Edit selected task
def edit_task():
    selected = task_listbox.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a task.")
        return

    index = selected[0]
    old_task = tasks[index]

    new_task = simpledialog.askstring(
        "Edit Task",
        "Enter the new task:",
        initialvalue=old_task
    )

    if new_task:
        tasks[index] = new_task

        task_listbox.delete(index)
        task_listbox.insert(index, new_task)

        save_tasks()


# Clear all tasks
def clear_tasks():
    if not tasks:
        return

    result = messagebox.askyesno(
        "Clear All",
        "Are you sure you want to delete all tasks?"
    )

    if result:
        tasks.clear()
        task_listbox.delete(0, tk.END)
        save_tasks()


# -----------------------------
# Main Program
# -----------------------------

tasks = load_tasks()

# Create main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("600x500")


# Heading
title_label = tk.Label(
    root,
    text="To-Do List",
    font=("Arial", 24, "bold")
)

title_label.pack(pady=20)


# Task entry
task_entry = tk.Entry(
    root,
    width=40,
    font=("Arial", 14)
)

task_entry.pack(pady=10)


# Add button
add_button = tk.Button(
    root,
    text="Add Task",
    command=add_task,
    width=15
)

add_button.pack(pady=5)


# List box
task_listbox = tk.Listbox(
    root,
    width=50,
    height=12,
    font=("Arial", 13)
)

task_listbox.pack(pady=15)


# Display saved tasks
for task in tasks:
    task_listbox.insert(tk.END, task)


# Edit button
edit_button = tk.Button(
    root,
    text="Edit Task",
    command=edit_task,
    width=15
)

edit_button.pack(pady=5)


# Delete button
delete_button = tk.Button(
    root,
    text="Delete Task",
    command=delete_task,
    width=15
)

delete_button.pack(pady=5)


# Clear all button
clear_button = tk.Button(
    root,
    text="Clear All",
    command=clear_tasks,
    width=15
)

clear_button.pack(pady=5)


# Start application
root.mainloop()
