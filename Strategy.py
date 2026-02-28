
from abc import ABC, abstractmethod


class IPaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(IPaymentStrategy):
    def pay(self, amount):
        print(f"Оплата {amount} руб. банковской картой")


class PayPalPayment(IPaymentStrategy):
    def pay(self, amount):
        print(f"Оплата {amount} руб. через PayPal")


class CryptoPayment(IPaymentStrategy):
    def pay(self, amount):
        print(f"Оплата {amount} руб. криптовалютой")


class PaymentContext:
    def __init__(self, strategy: IPaymentStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: IPaymentStrategy):
        self._strategy = strategy

    def execute_payment(self, amount):
        self._strategy.pay(amount)


if __name__ == "__main__":
    print("Выберите способ оплаты:")
    print("1 - Банковская карта")
    print("2 - PayPal")
    print("3 - Криптовалюта")

    choice = input("Введите номер: ")
    amount = float(input("Введите сумму: "))

    if choice == "1":
        strategy = CreditCardPayment()
    elif choice == "2":
        strategy = PayPalPayment()
    elif choice == "3":
        strategy = CryptoPayment()
    else:
        print("Неверный выбор")
        exit()

    context = PaymentContext(strategy)
    context.execute_payment(amount)

