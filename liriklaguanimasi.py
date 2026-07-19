import tkinter as tk

class LyricSyncApp:
    def __init__(self, root):
        self.root = root
        
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        
        self.root.geometry("400x250+200+300")
        self.root.configure(bg="white")
        
        self.label = tk.Label(
            root, 
            text="", 
            font=("Helvetica", 20, "bold"), 
            bg="white", 
            fg="#222222", 
            wraplength=350, 
            justify="left",
            anchor="w"
        )
        self.label.pack(expand=True, fill="both", padx=30, pady=30)
        
        self.daftar_lirik = [
            ("I was doing fine without ya", 2500),
            ("'Til I saw your face, now I can't erase", 3800),
            ("Givin' in to all his bullshit", 2800),
            ("Is this what you want?\nIs this who you are?", 4200),
            ("I was doing fine without ya", 2500),
            ("'Til I saw your eyes turn away from mine", 3800),
            ("Oh, sweet darling, where he wants ya", 4000)
        ]
        self.index = 0
        
        self.root.bind("<Button-1>", self.start_drag)
        self.root.bind("<B1-Motion>", self. drag_window)
        self.label.bind("<Button-1>", self.start_drag)
        self.label.bind("<B1-Motion>", self.drag_window)
        
        self.update_lyrics()

    def start_drag(self, event):
        self.x = event.x
        self.y = event.y

    def drag_window(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def update_lyrics(self):
        if self.index < len(self.daftar_lirik):
            teks, durasi = self.daftar_lirik[self.index]
            self.label.config(text=teks)
            self.index += 1
            self.root.after(durasi, self.update_lyrics)
        else:
            self.label.config(text="Code by: pitri_092", font=("Helvetica", 14, "italic"))
            self.root.after(3000, self.root.destroy)

if __name__ == "__main__":
    root = tk.Tk()
    app = LyricSyncApp(root)
    root.mainloop()