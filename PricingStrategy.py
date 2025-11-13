from abc import ABC, abstractmethod

class PricingStrategy(ABC):
    @abstractmethod
    def price(self, vehicle, duration_minutes): pass

class TicketPricing(PricingStrategy):
    rates = {'sedan': 5.0, 'suv': 7.0, 'microbus': 9.0}
    def price(self, vehicle, duration_minutes):
        hours = max(1, (duration_minutes + 59) // 60)
        rate = self.rates.get(vehicle.__class__.__name__.lower(), 5.0)
        return rate * hours

class SubscriptionPricing(PricingStrategy):
    rates = {'sedan': 100.0, 'suv': 140.0, 'microbus': 180.0}
    def price(self, vehicle, duration_minutes):
        return self.rates.get(vehicle.__class__.__name__.lower(), 100.0)