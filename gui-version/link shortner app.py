import tkinter as tk
from tkinter import ttk
import pyshorteners

class LINK_SHORTNER():

    def __init__(self):
        self.root = tk.Tk()
        self.style = ttk.Style()
        self.root.title("Link Shortner V1")
        self.root.geometry("500x300")
        # self.root.configure(bg="#252526")

        self.style.configure("Styled.TButton", font=("Segoe UI", 12,), foreground="black", background="#0888FF",padding= 10)

        self.label = tk.Label(self.root,text="Link Shortner",font=("Segoe UI", 14, "bold"),foreground="black")
        self.label.pack(pady=30)

        self.frame = tk.Frame(self.root)
        self.frame.pack(pady=20,padx=35)


        self.textbox = tk.Text(self.frame,font=("Arial", 14), height=1, width=30)
        self.textbox.pack(side="left",padx=5)

        self.btn = ttk.Button(self.root,text="Short",command=self.link_short,style="Styled.TButton")
        self.btn.pack(pady=10)

        self.btn = ttk.Button(self.frame,text="copy",style="Styled.TButton",command=self.copy_link)
        self.btn.pack(side="right",padx=10)

        

        self.root.mainloop()

    def link_short(self):
        link = self.textbox.get("1.0", tk.END)
        shortner = pyshorteners.Shortener()
        x = shortner.tinyurl.short(link)
        self.textbox.delete("1.0", tk.END)
        self.textbox.insert("1.0", x)

    def copy_link(self):
        link = self.textbox.get("1.0", tk.END)
        self.root.clipboard_clear()
        self.root.clipboard_append(link)







LINK_SHORTNER()
