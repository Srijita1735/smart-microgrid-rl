import numpy as np
import matplotlib.pyplot as plt
from microgrid_env import MicrogridEnv
from stable_baselines3 import PPO


model = PPO.load("ppo_microgrid")

env = MicrogridEnv()
state = env.reset()

hours = []
solar_list = []
grid_list = []
battery_list = []

for step in range(24):

    # RL action
    action, _ = model.predict(state)

    state, reward, done, _ = env.step(action)

    hour = step
    solar = state[1] * 50
    demand = state[2] * 50
    battery_soc = state[3]

    battery_supply = battery_soc * 10
    grid_usage = max(0, demand - solar - battery_supply)

    hours.append(hour)
    solar_list.append(solar)
    grid_list.append(grid_usage)
    battery_list.append(battery_soc)



plt.figure()
plt.plot(hours, solar_list)
plt.title("Solar Generation (RL) vs Time")
plt.xlabel("Hour")
plt.ylabel("Solar")
plt.grid()
plt.show()

plt.figure()
plt.plot(hours, grid_list)
plt.title("Grid Usage (RL) vs Time")
plt.xlabel("Hour")
plt.ylabel("Grid Usage")
plt.grid()
plt.show()

plt.figure()
plt.plot(hours, battery_list)
plt.title("Battery SOC (RL) vs Time")
plt.xlabel("Hour")
plt.ylabel("SOC")
plt.grid()
plt.show()