import tkinter as tk
from tkinter import ttk
from views.user_view import UserView
from views.product_view import ProductView

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestão v1.0")
        self.geometry("600x500")

        # Estilo
        style = ttk.Style(self)
        style.theme_use("clam")

        # Criação das Abas (Notebook)
        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Adicionando as Views
        self.tab_users = UserView(notebook)
        self.tab_products = ProductView(notebook)

        notebook.add(self.tab_users, text=" Usuários ")
        notebook.add(self.tab_products, text=" Produtos ")

if __name__ == "__main__":
    app = App()
    app.mainloop()