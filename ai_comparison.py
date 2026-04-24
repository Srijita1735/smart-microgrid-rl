import numpy as np
from microgrid_env import MicrogridEnv
from stable_baselines3 import PPO


def run_rl():

    env = MicrogridEnv()
    model = PPO.load("microgrid_ppo")

    obs = env.reset()

    total_cost = 0
    total_grid = 0

    for _ in range(24):
        action, _ = model.predict(obs)
        obs, reward, done, _ = env.step(action)

        price = env.get_state()[4] * 15
        grid = max(0, reward * -1)

        total_cost += grid * price
        total_grid += grid

    return total_cost, total_grid


def run_random():

    env = MicrogridEnv()
    obs = env.reset()

    total_cost = 0
    total_grid = 0

    for _ in range(24):
        action = np.random.randint(0, 3)
        obs, reward, done, _ = env.step(action)

        price = env.get_state()[4] * 15
        grid = max(0, reward * -1)

        total_cost += grid * price
        total_grid += grid

    return total_cost, total_grid


def run_rule_based():

    env = MicrogridEnv()
    obs = env.reset()

    total_cost = 0
    total_grid = 0

    for _ in range(24):

        state = env.get_state()
        solar = state[1]
        soc = state[3]
        price = state[4]

        if solar > 0.3:
            action = 1
        elif price > 0.7 and soc > 0.3:
            action = 2
        else:
            action = 0

        obs, reward, done, _ = env.step(action)

        grid = max(0, reward * -1)

        total_cost += grid * (price * 15)
        total_grid += grid

    return total_cost, total_grid


rl_cost, rl_grid = run_rl()
rand_cost, rand_grid = run_random()
rule_cost, rule_grid = run_rule_based()

print("RL     → Cost:", rl_cost, "Grid:", rl_grid)
print("Random → Cost:", rand_cost, "Grid:", rand_grid)
print("Rule   → Cost:", rule_cost, "Grid:", rule_grid)