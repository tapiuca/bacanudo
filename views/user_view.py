import tkinter as tk
from tkinter import ttk, messagebox
from database import DataStore

class UserView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        # Formulário
        form_frame = ttk.LabelFrame(self, text="Novo Usuário", padding=10)
        form_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(form_frame, text="Nome:").grid(row=0, column=0, sticky="w")
        self.ent_name = ttk.Entry(form_frame)
        self.ent_name.grid(row=0, column=1, fill="x", expand=True, padx=5)

        ttk.Label(form_frame, text="Email:").grid(row=1, column=0, sticky="w")
        self.ent_email = ttk.Entry(form_frame)
        self.ent_email.grid(row=1, column=1, fill="x", expand=True, padx=5)

        btn_add = ttk.Button(form_frame, text="Cadastrar", command=self.save_user)
        btn_add.grid(row=2, column=0, columnspan=2, pady=10)

        # Tabela (Treeview)
        self.tree = ttk.Treeview(self, columns=("Nome", "Email"), show="headings")
        self.tree.heading("Nome", text="Nome")
        self.tree.heading("Email", text="Email")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def save_user(self):
        name = self.ent_name.get()
        email = self.ent_email.get()
        if name and email:
            DataStore.add_user(name, email)
            self.tree.insert("", "end", values=(name, email))
            self.ent_name.delete(0, tk.END)
            self.ent_email.delete(0, tk.END)
        else:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")