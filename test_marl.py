from marl_env import MultiAgentEnv
from stable_baselines3 import PPO

env = MultiAgentEnv()
model = PPO.load("marl_model")

obs = env.reset()

print("\n--- MARL TEST START ---\n")

total_reward = 0

for step in range(24):

    action, _ = model.predict(obs)

    obs, reward, done, _ = env.step(action)

    total_reward += reward

    battery_action, ev_action, grid_action = action

    print(
        f"Step {step:02d} | "
        f"Battery: {battery_action} | "
        f"EV: {ev_action} | "
        f"Grid: {grid_action} | "
        f"Reward: {round(reward, 2)}"
    )

print("\n--- TEST COMPLETE ---")
print(f"Total Reward: {round(total_reward, 2)}")