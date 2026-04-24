import gym
import numpy as np
from gym import spaces
from solar_model import get_solar
from grid import get_price
from battery import Battery
from predict_solar import predict_solar
from ev_model import EV, smart_ev_charging, v2g_discharge


class MicrogridEnv(gym.Env):

    def __init__(self):
        super().__init__()

        self.hour = 0
        self.battery = Battery()
        self.ev = EV()
        self.solar_history = [0]*6

        self.action_space = spaces.Discrete(5)

        self.observation_space = spaces.Box(
            low=np.zeros(6),
            high=np.ones(6),
            dtype=np.float32
        )

    def reset(self):
        self.hour = 0
        self.battery = Battery()
        self.ev = EV()
        self.solar_history = [0]*6
        return self.get_state()

    def get_state(self):

        real_solar = get_solar(self.hour)

        self.solar_history.pop(0)
        self.solar_history.append(real_solar)

        solar = predict_solar(self.solar_history)

        
        weather_factor = np.random.choice([0.4, 0.6, 0.8, 1.0])
        solar *= weather_factor

        
        demand = np.random.uniform(5, 15)

        if np.random.rand() < 0.3:
            demand += np.random.uniform(5, 10)

        
        self.ev.update_availability(self.hour)

        return np.array([
            self.hour / 24,
            solar / 50,
            demand / 50,
            self.battery.soc,
            self.battery.health,
            (self.ev.energy / self.ev.capacity) if self.ev.available else 0
        ], dtype=np.float32)

    def step(self, action):

        real_solar = get_solar(self.hour)

        self.solar_history.pop(0)
        self.solar_history.append(real_solar)

        solar = predict_solar(self.solar_history)

        
        weather_factor = np.random.choice([0.4, 0.6, 0.8, 1.0])
        solar *= weather_factor

        demand = np.random.uniform(5, 15)

        if np.random.rand() < 0.3:
            demand += np.random.uniform(5, 10)

        price = get_price(self.hour)

        
        self.ev.update_availability(self.hour)

        
        if action == 1:
            self.battery.charge(5)
        elif action == 2:
            self.battery.discharge(5)

        
        if self.ev.available:
            ev_charge = smart_ev_charging(self.hour, solar, self.battery.soc, self.ev)
            self.ev.charge(ev_charge * 0.1)

        
        ev_supply = v2g_discharge(self.hour, demand, self.ev)

        battery_supply = self.battery.soc * 10

        total_supply = solar + battery_supply + ev_supply

        grid_usage = max(0, demand - total_supply)

        
        carbon = grid_usage * 0.5

       
        reward = 0

        reward += solar * 1.5
        reward -= min(grid_usage * price * 1.5, 40)
        reward -= carbon * 2
        reward -= (1 - self.battery.health) * 5
        reward -= abs(self.battery.soc - 0.5)

        if action == 1:
            reward -= 0.8

        if action == 3 or action == 4:
            reward += 0.5

        if action == 4 and self.ev.energy < 10:
            reward -= 2

        if action == 0:
            reward -= 0.3

        reward = max(reward, -40)

        self.hour += 1
        done = self.hour >= 24

        return self.get_state(), reward, done, {}