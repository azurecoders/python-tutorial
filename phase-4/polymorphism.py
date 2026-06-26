class PaymentGateway:
    def pay(self, amount):
        raise NotImplementedError("The subclasses should use pay function")

class Stripe(PaymentGateway):
    def pay(self, amount):
        print(f"Charing Rs. {amount} using Stripe")

class PayPal(PaymentGateway):
    def pay(self, amount):
        print(f"Charing Rs. {amount} using PayPal")

class JazzCash(PaymentGateway):
    def pay(self, amount):
        print(f"Charing Rs. {amount} using JazzCash")

class EasyPaisa(PaymentGateway):
    def pay(self, amount):
        print(f"Charing Rs. {amount} using EasyPaisa")
    
payments = [
    Stripe(),
    PayPal(),
    JazzCash(),
    EasyPaisa()
]

for gateway in payments:
    gateway.pay(1000)