from shopping_cart import ShoppingCart
from shipping_offers import OneDayFreeShipping, ThreeDaysFreeShipping, TwoHourFreeShipping, TwoDaysFreeShipping
from discounts import SubscribedProductDicsount
from products import Product
from users import User


def main():
    user = User("1", "Lucky", True)
    shipping_offers_list = [
        TwoHourFreeShipping(), OneDayFreeShipping(), TwoDaysFreeShipping(), ThreeDaysFreeShipping()
    ]
    discount_offers_list  = [
        SubscribedProductDicsount()
    ]
    cart1 = ShoppingCart(user, discount_offers_list, shipping_offers_list)

    p1 = Product("Alu", "grocery", 20, True)
    p2 = Product("kali", "tabjgj", 134, True)

    cart1.add_product(p1)
    cart1.add_product(p2)

    cart1.get_shipping_details()
    cart1.get_total_discount()


main()
