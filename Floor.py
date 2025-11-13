class Floor:
    def __init__(self, index, capacity, vehicle_type=None):
        self.index = index
        self.capacity = capacity
        self.vehicle_type = vehicle_type
        self.occupied = {}
    
    def can_park(self, vehicle):
        return (not self.vehicle_type) or (vehicle.__class__.__name__ == self.vehicle_type)
    
    def has_space(self):
        return len(self.occupied) < self.capacity
    
    def park(self, vehicle):
        if self.has_space() and self.can_park(vehicle):
            self.occupied[vehicle.plate] = vehicle
            return True
        return False
    
    def leave(self, plate):
        return self.occupied.pop(plate, None)