import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog


def open_file():
    file_path = filedialog.askopenfilename(
        title="Choose a file to open",
        filetypes=[("All files", "*.*")],
    )
    if file_path:
        os.startfile(file_path)


def copy_file():
    file_path = filedialog.askopenfilename(
        title="Choose a file to copy",
        filetypes=[("All files", "*.*")],
    )
    if not file_path:
        return

    destination = filedialog.askdirectory(title="Choose a destination folder")
    if not destination:
        return

    try:
        shutil.copy(file_path, destination)
    except OSError as error:
        messagebox.showerror("Copy failed", str(error))
    else:
        messagebox.showinfo("File copied", "The file was copied successfully.")


def delete_file():
    file_path = filedialog.askopenfilename(
        title="Choose a file to delete",
        filetypes=[("All files", "*.*")],
    )
    if not file_path:
        return

    try:
        os.remove(file_path)
    except OSError as error:
        messagebox.showerror("Delete failed", str(error))
    else:
        messagebox.showinfo("File deleted", "The file was deleted successfully.")


def rename_file():
    file_path = filedialog.askopenfilename(
        title="Choose a file to rename",
        filetypes=[("All files", "*.*")],
    )
    if not file_path:
        return

    new_name = simpledialog.askstring(
        "Rename file",
        "Enter the new file name:",
        initialvalue=os.path.basename(file_path),
    )
    if not new_name:
        return

    new_path = os.path.join(os.path.dirname(file_path), new_name)
    try:
        os.rename(file_path, new_path)
    except OSError as error:
        messagebox.showerror("Rename failed", str(error))
    else:
        messagebox.showinfo("File renamed", "The file was renamed successfully.")


def open_folder():
    folder_path = filedialog.askdirectory(title="Choose a folder to open")
    if folder_path:
        os.startfile(folder_path)


def delete_folder():
    folder_path = filedialog.askdirectory(title="Choose an empty folder to delete")
    if not folder_path:
        return

    try:
        os.rmdir(folder_path)
    except OSError as error:
        messagebox.showerror("Delete failed", str(error))
    else:
        messagebox.showinfo("Folder deleted", "The folder was deleted successfully.")


def move_folder():
    folder_path = filedialog.askdirectory(title="Choose a folder to move")
    if not folder_path:
        return

    destination = filedialog.askdirectory(title="Choose a destination folder")
    if not destination:
        return

    try:
        shutil.move(folder_path, destination)
    except OSError as error:
        messagebox.showerror("Move failed", str(error))
    else:
        messagebox.showinfo("Folder moved", "The folder was moved successfully.")


def list_files_in_folder():
    folder_path = filedialog.askdirectory(title="Choose a folder")
    if not folder_path:
        return

    try:
        files = sorted(os.listdir(folder_path))
    except OSError as error:
        messagebox.showerror("Could not list files", str(error))
        return

    window = tk.Toplevel(root)
    window.title("Files in folder")
    window.geometry("350x300")

    file_list = tk.Listbox(window, font=("Georgia", 10))
    scrollbar = tk.Scrollbar(window, orient=tk.VERTICAL, command=file_list.yview)
    file_list.config(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    file_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    for file_name in files:
        file_list.insert(tk.END, file_name)


title = "DataFlair File Manager"
background = "Yellow"
button_font = ("Times New Roman", 13)
button_background = "Turquoise"

root = tk.Tk()
root.title(title)
root.geometry("300x400")
root.resizable(0, 0)
root.config(bg=background)

tk.Label(
    root,
    text=title,
    font=("Comic Sans MS", 15),
    bg=background,
    wraplength=280,
).place(x=20, y=0)

buttons = [
    ("Open a file", open_file),
    ("Copy a file", copy_file),
    ("Rename a file", rename_file),
    ("Delete a file", delete_file),
    ("Open a folder", open_folder),
    ("Delete a folder", delete_folder),
    ("Move a folder", move_folder),
    ("List files in a folder", list_files_in_folder),
]

for index, (label, command) in enumerate(buttons):
    tk.Button(
        root,
        text=label,
        width=24,
        font=button_font,
        bg=button_background,
        command=command,
    ).place(x=30, y=45 + index * 42)

root.mainloop()
