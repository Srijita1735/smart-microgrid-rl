class Battery:

    def __init__(self):
        self.capacity = 100
        self.soc = 0.5
        self.health = 1.0
        self.cycle_count = 0

    def charge(self, amount):
        prev_soc = self.soc
        self.soc = min(1.0, self.soc + amount / self.capacity)

        if prev_soc < 0.2 and self.soc > 0.8:
            self.cycle_count += 1

    def discharge(self, amount):
        prev_soc = self.soc
        self.soc = max(0.0, self.soc - amount / self.capacity)

        dod = abs(prev_soc - self.soc)

        if prev_soc > 0.8 and self.soc < 0.2:
            self.cycle_count += 1

        degradation = 0.002 * dod + 0.0002 * self.cycle_count
        self.health = max(0.5, self.health - degradation)