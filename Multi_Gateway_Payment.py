# Assignment 1 

from abc import ABC, abstractmethod
from typing import Dict, Type


# Payment Method
class PaymentMethod(ABC):

    def __init__(self, **details):
        self.details = details

    @abstractmethod
    def get_details(self) -> str:
        pass

    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass


class RazorpayCardPayment(PaymentMethod):

    def get_details(self):
        return self.details["card_number"]

    def pay(self, amount):
        print("Card Number:", self.get_details())
        print(f"Payment of Rs. {amount:.2f} successful through Razorpay Card")
        return True


class RazorpayUPIPayment(PaymentMethod):

    def get_details(self):
        return self.details["upi_id"]

    def pay(self, amount):
        print("UPI ID:", self.get_details())
        print(f"Payment of Rs. {amount:.2f} successful through Razorpay UPI")
        return True


class StripeCardPayment(PaymentMethod):

    def get_details(self):
        return self.details["card_number"]

    def pay(self, amount):
        print("Card Number:", self.get_details())
        print(f"Payment of Rs. {amount:.2f} successful through Stripe Card")
        return True


class StripeUPIPayment(PaymentMethod):

    def get_details(self):
        return self.details["upi_id"]

    def pay(self, amount):
        print("UPI ID:", self.get_details())
        print(f"Payment of Rs. {amount:.2f} successful through Stripe UPI")
        return True


# Payment Method Factory
class FactoryPaymentMethod(ABC):

    factory: Dict[str, Type[PaymentMethod]] = {}

    @classmethod
    def get_payment_object(cls, method_type: str, **kwargs):

        if method_type in cls.factory:
            return cls.factory[method_type](**kwargs)

        raise ValueError("Invalid payment method")


class RazorpayFactory(FactoryPaymentMethod):

    factory = {
        "card": RazorpayCardPayment,
        "upi": RazorpayUPIPayment
    }


class StripeFactory(FactoryPaymentMethod):

    factory = {
        "card": StripeCardPayment,
        "upi": StripeUPIPayment
    }


# Aggregator
class Aggregator(ABC):

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def call_get_payment_object(self, method_type: str,
                                amount: float, **kwargs) -> bool:
        pass


class RazorpayAggregator(Aggregator):

    def __init__(self):
        super().__init__("Razorpay")
        self.processing_fee = 2.0

    def call_get_payment_object(self, method_type, amount, **kwargs):

        payment = RazorpayFactory.get_payment_object(
            method_type, **kwargs
        )

        fee = amount * self.processing_fee / 100
        total = amount + fee

        print(f"Processing Fee: Rs. {fee:.2f}")
        print(f"Total Amount: Rs. {total:.2f}")

        return payment.pay(total)


class StripeAggregator(Aggregator):

    def __init__(self):
        super().__init__("Stripe")
        self.processing_fee = 2.9

    def call_get_payment_object(self, method_type, amount, **kwargs):

        payment = StripeFactory.get_payment_object(
            method_type, **kwargs
        )

        fee = amount * self.processing_fee / 100
        total = amount + fee

        print(f"Processing Fee: Rs. {fee:.2f}")
        print(f"Total Amount: Rs. {total:.2f}")

        return payment.pay(total)


# Aggregator Factory
class AggregatorFactory:

    factory = {
        "stripe": StripeAggregator,
        "razorpay": RazorpayAggregator
    }

    @classmethod
    def get_aggregator_object(cls, aggregator_name: str):

        if aggregator_name in cls.factory:
            return cls.factory[aggregator_name]()

        raise ValueError("Invalid aggregator")


# Main Program
def main():

    print("\n----- Payment Processing Engine -----")
    print("Simulation only. Use dummy payment details.")
    print("Available Gateways: Stripe and Razorpay")

    try:
        gateway = input("Enter payment gateway: ").strip().lower()

        aggregator = AggregatorFactory.get_aggregator_object(gateway)

        print("\nAvailable Payment Methods: Card and UPI")

        method = input("Enter payment method: ").strip().lower()

        if method == "card":

            card = input("Enter dummy card number: ")

            if len(card) != 16 or not card.isdigit():
                print("Invalid card number")
                return

            details = {"card_number": card}

        elif method == "upi":

            upi = input("Enter dummy UPI ID: ")

            if upi.count("@") != 1 or not all(upi.split("@")):
                print("Invalid UPI ID")
                return

            details = {"upi_id": upi}

        else:
            print("Invalid payment method")
            return

        amount = float(input("Enter amount: "))

        if not 0 < amount < float("inf"):
            print("Invalid amount")
            return

        print("\n----- Transaction Details -----")

        print("Payment Gateway:", aggregator.name)
        print(f"Amount: Rs. {amount:.2f}")

        status = aggregator.call_get_payment_object(
            method, amount, **details
        )

        if status:
            print("Transaction Successful")
        else:
            print("Transaction Failed")

    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
