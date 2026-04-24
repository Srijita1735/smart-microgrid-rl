import matplotlib.pyplot as plt


def plot_results(grid_usage, solar, battery_soc):

    hours = list(range(len(grid_usage)))

    plt.figure()
    plt.plot(hours, grid_usage)
    plt.xlabel("Hour")
    plt.ylabel("Grid Usage")
    plt.title("Grid Usage vs Time")
    plt.show()

    plt.figure()
    plt.plot(hours, solar)
    plt.xlabel("Hour")
    plt.ylabel("Solar Generation")
    plt.title("Solar Generation vs Time")
    plt.show()

    plt.figure()
    plt.plot(hours, battery_soc)
    plt.xlabel("Hour")
    plt.ylabel("Battery SOC")
    plt.title("Battery SOC vs Time")
    plt.show()