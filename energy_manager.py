def manage_energy(solar, demand, battery_soc):

    battery_used = 0

    remaining_demand = max(0, demand - solar)

    battery_available = battery_soc * 100

    if solar > demand:
        battery_used = 0

    elif remaining_demand > 5:
        battery_used = min(battery_available, remaining_demand)

    remaining_demand = max(0, remaining_demand - battery_used)

    grid_usage = remaining_demand

    return battery_used, grid_usage