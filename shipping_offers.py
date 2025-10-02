from abc import ABC, abstractmethod


class ShippingOffer(ABC):
    @abstractmethod
    def apply(self, cart):
        pass

# Users should be able to add a product to the shopping cart
# If the orders net value is greater than 35$ offer 2 days free shipping
# If the user is a prime user offer 2 day free shipping
# if the cart value is greater than 125$ offer 1 day free shipping
# Free 2hour shopping if prime member, if the item > 25$ and Items are grocerry

class TwoHourFreeShipping(ShippingOffer):
    def apply(self, cart):
        all_grocers = all(product.type == "grocery" for product in cart.cart)
        if not all_grocers:
            return
        total_price = sum((product.price for product in cart.cart))
        if total_price > 25:
            return "2 Hour Shipping"
    

class OneDayFreeShipping(ShippingOffer):
    def apply(self, cart):
        total_price = sum((product.price for product in cart.cart))
        if total_price > 125:
            return "1 day free shipping"
        

class TwoDaysFreeShipping(ShippingOffer):
    def apply(self, cart):
        if cart.user.isPrimeMember:
            return "Two Day Free Shipping"
        

class ThreeDaysFreeShipping(ShippingOffer):
    def apply(self, cart):
        total_price = sum((product.price for product in cart.cart))
        if total_price > 35:
            return "Three day free Shipping"
        
        