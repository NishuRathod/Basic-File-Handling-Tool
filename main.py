import tkinter as tk
from tkinter import filedialog, messagebox
from app.file_manager import FileManager
from app.text_processor import TextProcessor

class FileHandlingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Handling GUI")
        self.root.geometry("700x500")

        self.file_path = "data/sample.txt"
        self.fm = FileManager(self.file_path)

        # Text area
        self.text_area = tk.Text(root, wrap="word", height=20)
        self.text_area.pack(padx=10, pady=10, fill="both", expand=True)

        # Buttons frame
        frame = tk.Frame(root)
        frame.pack(pady=5)

        tk.Button(frame, text="Open File", command=self.open_file).grid(row=0, column=0, padx=5)
        tk.Button(frame, text="Find Word", command=self.find_word).grid(row=0, column=1, padx=5)
        tk.Button(frame, text="Replace Word", command=self.replace_word).grid(row=0, column=2, padx=5)
        tk.Button(frame, text="Save File", command=self.save_file).grid(row=0, column=3, padx=5)

        self.open_file()

    def open_file(self):
        data = self.fm.read_file()
        if data is None:
            messagebox.showerror("Error", f"File not found: {self.file_path}")
            return
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, data)

    def find_word(self):
        word = tk.simpledialog.askstring("Find Word", "Enter word to find:")
        if word:
            text = self.text_area.get(1.0, tk.END)
            count = TextProcessor.find_word(text, word)
            messagebox.showinfo("Result", f"'{word}' found {count} time(s)")

    def replace_word(self):
        old_word = tk.simpledialog.askstring("Replace Word", "Enter word to replace:")
        if not old_word:
            return
        new_word = tk.simpledialog.askstring("Replace Word", "Enter new word:")
        if new_word is None:
            return
        text = self.text_area.get(1.0, tk.END)
        new_text = TextProcessor.replace_word(text, old_word, new_word)
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, new_text)
        messagebox.showinfo("Success", f"All occurrences of '{old_word}' replaced with '{new_word}'")

    def save_file(self):
        text = self.text_area.get(1.0, tk.END)
        success = self.fm.write_file(text)
        if success:
            messagebox.showinfo("Success", "File saved successfully")
        else:
            messagebox.showerror("Error", "Failed to save file")

if __name__ == "__main__":
    root = tk.Tk()
    app = FileHandlingApp(root)
    root.mainloop()
