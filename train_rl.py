from stable_baselines3 import PPO
from microgrid_env import MicrogridEnv


env = MicrogridEnv()


model = PPO(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=0.0003,
    n_steps=2048,
    batch_size=64,
)

model.learn(total_timesteps=100000)


model.save("ppo_microgrid")

print(" Model saved as ppo_microgrid.zip")