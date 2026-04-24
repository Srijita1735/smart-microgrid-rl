def calculate_metrics(grid_usage_list, price_list):

    total_cost = 0
    total_energy = 0
    peak_load = 0
    carbon_emission = 0

    for i in range(len(grid_usage_list)):

        grid = float(grid_usage_list[i])
        price = float(price_list[i])

        total_cost += grid * price
        total_energy += grid

        if grid > peak_load:
            peak_load = grid

        carbon_emission += grid * 0.82

    energy_efficiency = 0
    if total_energy > 0:
        energy_efficiency = (total_energy - peak_load) / total_energy

    total_cost *= 1000
    carbon_emission *= 100
    peak_load *= 50

    return {
        "total_cost": round(total_cost, 2),
        "carbon_emission": round(carbon_emission, 2),
        "peak_load": round(peak_load, 2),
        "energy_efficiency": round(energy_efficiency, 3)
    }