import gym
import numpy as np
from gym import spaces
from solar_model import get_solar
from grid import get_price
from battery import Battery


class MultiAgentEnv(gym.Env):

    def __init__(self):
        super(MultiAgentEnv, self).__init__()

        self.hour = 0
        self.battery = Battery()

        self.action_space = spaces.MultiDiscrete([3, 3, 2])

        self.observation_space = spaces.Box(
            low=np.zeros(5),
            high=np.ones(5),
            dtype=np.float32
        )

    def reset(self):
        self.hour = 0
        self.battery.soc = 0.5
        return self.get_state()

    def get_state(self):

        solar = get_solar(self.hour)
        price = get_price(self.hour)

        demand = np.random.uniform(8, 15)

        return np.array([
            self.hour / 24,
            solar / 50,
            demand / 50,
            self.battery.soc,
            price / 15
        ], dtype=np.float32)

    def step(self, actions):

        battery_action, ev_action, grid_action = actions

        solar = get_solar(self.hour)
        price = get_price(self.hour)
        demand = np.random.uniform(8, 15)

        
        if battery_action == 1:
            self.battery.charge(5)
        elif battery_action == 2:
            self.battery.discharge(5)

        
        if ev_action == 1:
            demand *= 0.9
        elif ev_action == 2:
            demand *= 0.75

       
        battery_support = self.battery.soc * 6

        if grid_action == 0:
            grid_usage = max(0, demand - solar - battery_support)
        else:
            grid_usage = max(0, demand - solar)

        #  FINAL BALANCED REWARD (FIXED)
        reward = 0

       
        reward += solar * 3

        
        reward -= grid_usage * price * 1.0

        
        if grid_action == 1 and grid_usage < 2:
            reward -= 1

        
        reward -= 0.5 * abs(self.battery.soc - 0.5)

        self.hour += 1
        done = self.hour >= 24

        return self.get_state(), reward, done, {}