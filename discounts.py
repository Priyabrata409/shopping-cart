from abc import ABC, abstractmethod

class Discounts(ABC):
    @abstractmethod
    def apply(self, cart):
        pass


class SubscribedProductDicsount(Discounts):
    def apply(self, cart):
        all_subscribed_products = all(product.is_subscribed for product in cart.cart)
        if all_subscribed_products:
            return "20 % Discount"
        

        