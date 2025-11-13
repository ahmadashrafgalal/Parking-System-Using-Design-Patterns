from GarageState import OpenState, FullState
from PricingStrategy import TicketPricing
from datetime import datetime

class Garage:
    _instance = None

    def __new__(cls, floors=None, events=None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.floors = floors or []
            cls._instance.state = OpenState()
            cls._instance.events = events
            cls._instance.pricing = TicketPricing()
            cls._instance.parked = {}
        return cls._instance

    def set_pricing(self, strategy):
        self.pricing = strategy

    def _notify(self, msg):
        if self.events:
            self.events.notify(msg)

    def _change_state(self, state):
        self.state = state
        self._notify(f"Garage state changed to {state.name()}")

    def park_vehicle(self, vehicle):
        if not self.state.can_enter(self):
            return False

        for floor in self.floors:
            if floor.has_space() and floor.can_park(vehicle):
                floor.park(vehicle)
                vehicle.entered_at = datetime.now()
                self.parked[vehicle.plate] = floor
                if all(not f.has_space() for f in self.floors):
                    self._change_state(FullState())
                self._notify(f"Vehicle {vehicle.plate} parked on floor {floor.index}")
                return True

        self._change_state(FullState())
        return False

    def exit_vehicle(self, plate):
        floor = self.parked.get(plate)
        if not floor:
            return None

        vehicle = floor.leave(plate)
        if not vehicle:
            return None

        duration = int((datetime.now() - vehicle.entered_at).total_seconds() // 60)
        amount = self.pricing.price(vehicle, duration)
        del self.parked[plate]
        
        if not isinstance(self.state, OpenState) and any(f.has_space() for f in self.floors) :
            self._change_state(OpenState())
        
        self._notify(f"Vehicle {plate} exited. Charge: {amount}")
        return amount
