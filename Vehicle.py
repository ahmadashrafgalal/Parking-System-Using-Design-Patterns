from abc import ABC

class Vehicle(ABC):
    def __init__(self, plate):
        self.plate = plate
        self.entered_at = None

class Sedan(Vehicle): pass
class SUV(Vehicle): pass
class MicroBus(Vehicle): pass

class VehicleFactory:
    _types = {"sedan": Sedan, "suv": SUV, "microbus": MicroBus}
    
    @staticmethod
    def create(vehicle_type, plate):
        vtype = VehicleFactory._types.get(vehicle_type.lower())
        if not vtype:
            raise ValueError(f"Unknown vehicle type: {vehicle_type}")
        return vtype(plate)