import numpy as np
import matplotlib.pyplot as plt
from microgrid_env import MicrogridEnv

env = MicrogridEnv()

state = env.reset()

hours = []
solar_list = []
grid_list = []
battery_list = []

for step in range(24):

    action = env.action_space.sample()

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
plt.title("Solar Generation vs Time")
plt.xlabel("Hour")
plt.ylabel("Solar")
plt.show()

plt.figure()
plt.plot(hours, grid_list)
plt.title("Grid Usage vs Time")
plt.xlabel("Hour")
plt.ylabel("Grid Usage")
plt.show()

plt.figure()
plt.plot(hours, battery_list)
plt.title("Battery SOC vs Time")
plt.xlabel("Hour")
plt.ylabel("SOC")
plt.show()