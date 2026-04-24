from microgrid_env import MicrogridEnv
from stable_baselines3 import PPO

env = MicrogridEnv()
model = PPO.load("rl_model")

obs = env.reset()

print("\n--- RL TEST START ---\n")

total_reward = 0

for step in range(24):

    action, _ = model.predict(obs)
    obs, reward, done, _ = env.step(action)

    total_reward += reward

    print(
        f"Step {step:02d} | "
        f"Action: {action} | "
        f"Reward: {round(reward, 2)}"
    )

print("\n--- TEST COMPLETE ---")
print(f"Total Reward: {round(total_reward, 2)}")