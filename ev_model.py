import numpy as np


class EV:

    def __init__(self):
        self.energy = 20
        self.capacity = 40

        self.priority = np.random.choice([1, 2, 3])
        self.deadline = np.random.randint(16, 23)

        
        self.arrival_time = np.random.randint(6, 18)
        self.available = False

    def update_availability(self, hour):
        if hour >= self.arrival_time:
            self.available = True

    def charge(self, amount):
        if self.available:
            self.energy = min(self.capacity, self.energy + amount)

    def discharge(self, amount):
        if self.available:
            self.energy = max(0, self.energy - amount)

    def get_urgency(self, hour):
        time_left = max(1, self.deadline - hour)
        return self.priority / time_left



def get_ev_demand(hour):

    if 7 <= hour <= 10:
        return 20
    elif 18 <= hour <= 22:
        return 25
    else:
        return 5



def smart_ev_charging(hour, solar, battery_soc, ev: EV):

    demand = get_ev_demand(hour)
    urgency = ev.get_urgency(hour)

    if solar > 12:
        return demand

    if 10 <= hour <= 15:
        return demand * 1.3

    if hour >= ev.deadline - 2:
        return demand

    if battery_soc > 0.6:
        return demand * 0.8

    if solar < 6 and urgency < 0.4:
        return 0

    return demand * 0.5



def v2g_discharge(hour, demand, ev: EV):

    if not ev.available:
        return 0

    if ev.energy > 10 and demand > 10:
        if 18 <= hour <= 22:
            discharge = min(10, ev.energy)
            ev.discharge(discharge)
            return discharge

    return 0