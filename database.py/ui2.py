class DataStore:
    users = []
    products = []

    @classmethod
    def add_user(cls, name, email):
        cls.users.append({"Nome": name, "Email": email})

    @classmethod
    def add_product(cls, name, price):
        cls.products.append({"Produto": name, "Preço": f"R$ {price}"})