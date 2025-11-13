from abc import ABC, abstractmethod

class GarageState(ABC):
    @abstractmethod
    def can_enter(self, garage): 
        pass
    @abstractmethod
    def name(self): 
        pass

class OpenState(GarageState):
    def can_enter(self, garage): 
        return True
    def name(self): 
        return "Open"

class FullState(GarageState):
    def can_enter(self, garage): 
        return False
    def name(self): 
        return "Full"