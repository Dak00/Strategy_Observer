from abc import ABC, abstractmethod


class IObserver(ABC):
    @abstractmethod
    def update(self, currency, rate):
        pass


class ISubject(ABC):
    @abstractmethod
    def attach(self, observer):
        pass

    @abstractmethod
    def detach(self, observer):
        pass

    @abstractmethod
    def notify(self):
        pass


class CurrencyExchange(ISubject):
    def __init__(self):
        self._observers = []
        self._rates = {}

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def set_rate(self, currency, rate):
        self._rates[currency] = rate
        self.notify(currency, rate)

    def notify(self, currency, rate):
        for observer in self._observers:
            observer.update(currency, rate)


class BankDisplay(IObserver):
    def update(self, currency, rate):
        print(f"[Банк] Новый курс {currency}: {rate}")


class MobileApp(IObserver):
    def update(self, currency, rate):
        print(f"[Мобильное приложение] Обновление: {currency} = {rate}")


class AnalystSystem(IObserver):
    def update(self, currency, rate):
        print(f"[Аналитическая система] Зафиксирован курс {currency}: {rate}")


if __name__ == "__main__":
    exchange = CurrencyExchange()

    bank = BankDisplay()
    app = MobileApp()
    analyst = AnalystSystem()

    exchange.attach(bank)
    exchange.attach(app)
    exchange.attach(analyst)

    exchange.set_rate("USD", 95.5)
    exchange.set_rate("EUR", 102.3)

    exchange.detach(app)

    exchange.set_rate("USD", 96.0)

