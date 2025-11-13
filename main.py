from datetime import datetime
import time
from EventManager import EventManager
from Floor import Floor
from Garage import Garage
from Vehicle import VehicleFactory
from PricingStrategy import TicketPricing

def logger(msg):
    print("[LOG]", msg)

events = EventManager()
events.subscribe(logger)

floors = [
    Floor(1, 2, "Sedan"),
    Floor(2, 2, "SUV"),
    Floor(3, 2, "MicroBus")
]

garage = Garage(floors, events)
garage.set_pricing(TicketPricing())

vehicles = [
    VehicleFactory.create("Sedan", "ABC-001"),
    VehicleFactory.create("SUV", "XYZ-123"),
    VehicleFactory.create("MicroBus", "BUS-9"),
    VehicleFactory.create("Sedan", "ABC-002"),
    VehicleFactory.create("Sedan", "ABC-003"),
    VehicleFactory.create("Sedan", "ABC-004"),
]

for v in vehicles:
    print(f"Park {v.plate}:", garage.park_vehicle(v))

time.sleep(1)
print("Exit ABC-001 charge:", garage.exit_vehicle("ABC-001"))