from microgrid_env import MicrogridEnv

env = MicrogridEnv()

state = env.reset()

for _ in range(24):
    action = 0  # idle
    state, reward, done, _ = env.step(action)

    print("State:", state, "Reward:", reward)

    if done:
        break