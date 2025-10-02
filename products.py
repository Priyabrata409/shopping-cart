class Product:
    def __init__(self, name, type, price: int, is_subscribed: bool):
        self.name = name
        self.type = type
        self.price = price
        self.is_subscribed = is_subscribed