class EventManager:
    def __init__(self):
        self.listeners = []
    
    def subscribe(self, fn):
        self.listeners.append(fn)
    
    def notify(self, msg):
        for fn in self.listeners:
            try:
                fn(msg)
            except Exception:
                pass