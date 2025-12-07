import tkinter as tk
from tkinter import messagebox

class CuteTodoApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("💖 My Todo List Pro & Cute 💖")
        self.geometry("450x550")
        self.configure(bg="#fff0f5") 

        self.tasks = []

        self.status_var = tk.StringVar()

        self._build_widgets()
        self.update_status()

    def _build_widgets(self):

        self.entry = tk.Entry(self, font=("Helvetica", 14), bd=0, relief="solid")
        self.entry.pack(pady=10, padx=15, fill=tk.X)
        self.entry.bind("<Return>", lambda event: self.add_task())

        self.btn_add = tk.Button(self, text="➕ Ajouter", font=("Helvetica", 12, "bold"),
                                 bg="#ff99cc", fg="white", activebackground="#ff66b2",
                                 bd=0, relief="raised", command=self.add_task)
        self.btn_add.pack(pady=5, ipadx=5, ipady=5)

        self.listbox = tk.Listbox(self, font=("Helvetica", 12), selectmode=tk.SINGLE,
                                  activestyle='none', bd=0, relief="solid", height=15)
        self.listbox.pack(pady=10, padx=15, fill=tk.BOTH, expand=True)

        frame = tk.Frame(self, bg="#fff0f5")
        frame.pack(pady=5)

        self.btn_done = tk.Button(frame, text="✅ Terminer", font=("Helvetica", 12),
                                  bg="#66cc99", fg="white", activebackground="#33aa77",
                                  bd=0, relief="raised", command=self.mark_done)
        self.btn_done.pack(side=tk.LEFT, padx=5, ipadx=5, ipady=5)

        self.btn_delete = tk.Button(frame, text="🗑 Supprimer", font=("Helvetica", 12),
                                    bg="#ff6666", fg="white", activebackground="#ff3333",
                                    bd=0, relief="raised", command=self.delete_task)
        self.btn_delete.pack(side=tk.LEFT, padx=5, ipadx=5, ipady=5)

        self.btn_clear = tk.Button(frame, text="🧹 Tout effacer", font=("Helvetica", 12),
                                   bg="#ff9966", fg="white", activebackground="#ff7733",
                                   bd=0, relief="raised", command=self.clear_tasks)
        self.btn_clear.pack(side=tk.LEFT, padx=5, ipadx=5, ipady=5)

        self.status_label = tk.Label(self, textvariable=self.status_var, font=("Helvetica", 12, "italic"),
                                     bg="#fff0f5", fg="#555555")
        self.status_label.pack(pady=5)


        for btn in [self.btn_add, self.btn_done, self.btn_delete, self.btn_clear]:
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#ffd6e8"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg=b.cget("bg")))

    def add_task(self):
        text = self.entry.get().strip()
        if text:
            self.tasks.append({"text": text, "done": False})
            self.entry.delete(0, tk.END)
            self.refresh_listbox()
            self.update_status()

    def mark_done(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        index = sel[0]
        self.tasks[index]["done"] = not self.tasks[index]["done"]
        self.refresh_listbox()
        self.update_status()

    def delete_task(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        index = sel[0]
        del self.tasks[index]
        self.refresh_listbox()
        self.update_status()

    def clear_tasks(self):
        if messagebox.askyesno("Confirmation", "Voulez-vous vraiment effacer toutes les tâches ?"):
            self.tasks.clear()
            self.refresh_listbox()
            self.update_status()

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            display_text = f"✔ {task['text']}" if task["done"] else task["text"]
            self.listbox.insert(tk.END, display_text)
            if task["done"]:
                self.listbox.itemconfig(tk.END, fg="grey", font=("Helvetica", 12, "italic"))

    def update_status(self):
        total = len(self.tasks)
        done = sum(1 for t in self.tasks if t["done"])
        self.status_var.set(f"{done} tâches terminées sur {total} 💖")

if __name__ == "__main__":
    app = CuteTodoApp()
    app.mainloop()
