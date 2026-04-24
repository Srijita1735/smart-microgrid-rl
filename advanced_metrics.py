from microgrid_env import MicrogridEnv
from stable_baselines3 import PPO


def run_rl():

    env = MicrogridEnv()
    model = PPO.load("microgrid_ppo")

    obs = env.reset()

    total_grid = 0
    total_solar = 0
    total_demand = 0

    for _ in range(24):

        action, _ = model.predict(obs)
        obs, reward, done, _ = env.step(action)

        state = env.get_state()

        solar = state[1] * 50
        demand = state[2] * 50

        grid = max(0, demand - solar)

        total_grid += grid
        total_solar += solar
        total_demand += demand

    return total_grid, total_solar, total_demand


def run_baseline():

    env = MicrogridEnv()
    obs = env.reset()

    total_grid = 0

    for _ in range(24):

        state = env.get_state()

        solar = state[1] * 50
        demand = state[2] * 50

        
        if solar >= demand:
            grid = 0
        else:
            grid = demand - solar

        total_grid += grid

        obs, _, _, _ = env.step(0)

    return total_grid


rl_grid, solar, demand = run_rl()
base_grid = run_baseline()

efficiency = (solar / demand) * 100
cost_saving = ((base_grid - rl_grid) / base_grid) * 100


if base_grid > 0:
    peak_shaving = ((base_grid - rl_grid) / base_grid) * 100
else:
    peak_shaving = 0


print("Energy Efficiency (%):", round(efficiency, 2))
print("Cost Savings (%):", round(cost_saving, 2))
print("Peak Shaving (%):", round(peak_shaving, 2))