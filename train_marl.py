from stable_baselines3 import PPO
from marl_env import MultiAgentEnv

env = MultiAgentEnv()

model = PPO("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=100000)

model.save("marl_model")