def calculate_reward(grid_usage, price, solar, battery_soc, action):

    reward = 0

    reward -= grid_usage * price * 2

    if price > 12 and grid_usage > 0:
        reward -= 15

    reward += solar * 1.2

    if grid_usage > 5:
        reward -= 5

    if battery_soc < 0.2:
        reward -= 5

    if battery_soc > 0.95:
        reward -= 2

    if action == 2 and battery_soc < 0.3:
        reward -= 3

    if action == 1 and solar < 5:
        reward -= 2

    reward -= 0.05

    return reward