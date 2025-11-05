import customtkinter as ctk
from tkinter import filedialog, messagebox
import os, shutil, time
from threading import Thread

# Sorting Logic 
def select_folder():
    folder = filedialog.askdirectory()
    if folder:
        folder_path.set(folder)

def sort_files():
    folder = folder_path.get()
    if not folder:
        messagebox.showwarning("Warning", "Please select a folder first!")
        return

    # Run sorting in a background thread so UI doesn’t freeze
    Thread(target=run_sorting, args=(folder,)).start()

def run_sorting(folder):
    progressbar.set(0)
    files = os.listdir(folder)
    total = len(files)
    count = 0

    for file in files:
        file_path = os.path.join(folder, file)
        if os.path.isfile(file_path):
            ext = file.split('.')[-1].lower()
            target_folder = os.path.join(folder, ext.upper() + "_Files")
            os.makedirs(target_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(target_folder, file))
        count += 1
        progressbar.set(count / total)
        time.sleep(0.05)  # small delay for smooth animation

    show_success()

def show_success():
    success_label.configure(text="✅ Sorting Completed Successfully!", text_color="#4caf50")
    progressbar.set(1)

# UI Design 
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Smart Download Sorter ⚡")
app.geometry("600x420")


title = ctk.CTkLabel(app, text="Smart Download Sorter", font=ctk.CTkFont(size=24, weight="bold"))
title.pack(pady=20)

folder_path = ctk.StringVar()
entry = ctk.CTkEntry(app, textvariable=folder_path, width=400, height=35, font=ctk.CTkFont(size=14))
entry.pack(pady=10)

browse_btn = ctk.CTkButton(app, text="📂 Browse Folder", command=select_folder, width=200, height=40, fg_color="#00adb5", hover_color="#008891")
browse_btn.pack(pady=10)


sort_btn = ctk.CTkButton(app, text="🚀 Sort Files", command=sort_files, width=200, height=45, fg_color="#4caf50", hover_color="#388e3c")
sort_btn.pack(pady=20)

progressbar = ctk.CTkProgressBar(app, width=400)
progressbar.pack(pady=10)
progressbar.set(0)

success_label = ctk.CTkLabel(app, text="", font=ctk.CTkFont(size=14))
success_label.pack(pady=10)

footer = ctk.CTkLabel(app, text="Made with ❤️ by Shivamanisai", font=ctk.CTkFont(size=12))
footer.pack(side="bottom", pady=10)

app.mainloop()
