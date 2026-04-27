import tkinter as tk
from tkinter import ttk, messagebox
from database import DataStore

class ProductView(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        form_frame = ttk.LabelFrame(self, text="Novo Produto", padding=10)
        form_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(form_frame, text="Produto:").grid(row=0, column=0, sticky="w")
        self.ent_prod = ttk.Entry(form_frame)
        self.ent_prod.grid(row=0, column=1, fill="x", expand=True, padx=5)

        ttk.Label(form_frame, text="Preço:").grid(row=1, column=0, sticky="w")
        self.ent_price = ttk.Entry(form_frame)
        self.ent_price.grid(row=1, column=1, fill="x", expand=True, padx=5)

        ttk.Button(form_frame, text="Cadastrar", command=self.save_product).grid(row=2, column=0, columnspan=2, pady=10)

        self.tree = ttk.Treeview(self, columns=("Produto", "Preço"), show="headings")
        self.tree.heading("Produto", text="Produto")
        self.tree.heading("Preço", text="Preço")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def save_product(self):
        prod = self.ent_prod.get()
        price = self.ent_price.get()
        if prod and price:
            DataStore.add_product(prod, price)
            self.tree.insert("", "end", values=(prod, f"R$ {price}"))
            self.ent_prod.delete(0, tk.END)
            self.ent_price.delete(0, tk.END)
        else:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")