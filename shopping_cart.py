from discounts import Discounts
from shipping_offers import ShippingOffer
from products import Product
from users import User


class ShoppingCart:
    def __init__(self, user: User, discounts: list[Discounts], shipping_offers: list[ShippingOffer]):
        self.discounts = discounts
        self.shipping_offers =  shipping_offers
        self.cart: list[Product] = []
        self.user = user

    def add_product(self, product: Product):
        self.cart.append(product)

    def get_shipping_details(self):
        for shipping in self.shipping_offers:
            result = shipping.apply(self)
            if result:
                print("You have Following shipping offer", result)
                return
    def get_total_discount(self):
        for discount in self.discounts:
            result = discount.apply(self)
            if result:
                print("You have this much discount", result)
                return

        

    