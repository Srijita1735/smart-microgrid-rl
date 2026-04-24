import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from microgrid_env import MicrogridEnv
from stable_baselines3 import PPO

st.set_page_config(layout="wide")
st.title("⚡ Smart Microgrid Simulator")


st.sidebar.header("Simulation Inputs")

weather = st.sidebar.selectbox("Weather", ["Sunny", "Cloudy", "Rainy"])
ev_load = st.sidebar.selectbox("EV Load", ["Low", "Medium", "High"])
grid_price_factor = st.sidebar.slider("Grid Price Multiplier", 0.5, 2.0, 1.0)
mode = st.sidebar.selectbox("Mode", ["Balanced", "Cost", "Carbon"])


if weather == "Sunny":
    solar_factor = 1.0
elif weather == "Cloudy":
    solar_factor = 0.7
else:
    solar_factor = 0.4


if ev_load == "Low":
    ev_multiplier = 0.8
elif ev_load == "Medium":
    ev_multiplier = 1.0
else:
    ev_multiplier = 1.3

model = PPO.load("ppo_microgrid")


if st.button("Run Simulation"):

    env = MicrogridEnv()
    state = env.reset()

    hours = []
    solar_list = []
    grid_list = []
    battery_list = []

    total_cost = 0
    total_carbon = 0

    for step in range(24):

        action, _ = model.predict(state)

        state, reward, done, _ = env.step(action)

        solar = state[1] * 50 * solar_factor
        demand = state[2] * 50 * ev_multiplier
        battery_soc = state[3]

        battery_supply = battery_soc * 10
        grid_usage = max(0, demand - solar - battery_supply)

        price = 5 * grid_price_factor
        carbon = grid_usage * 0.5

        total_cost += grid_usage * price
        total_carbon += carbon

        hours.append(step)
        solar_list.append(solar)
        grid_list.append(grid_usage)
        battery_list.append(battery_soc)

    
    col1, col2, col3 = st.columns(3)

    col1.metric(" Total Cost", round(total_cost, 2))
    col2.metric("Carbon Emission", round(total_carbon, 2))
    col3.metric(" Avg Grid Usage", round(np.mean(grid_list), 2))

    
    st.subheader(" Solar Generation")
    fig1 = plt.figure()
    plt.plot(hours, solar_list)
    plt.xlabel("Hour")
    plt.ylabel("Solar")
    plt.grid()
    st.pyplot(fig1)

    st.subheader(" Grid Usage")
    fig2 = plt.figure()
    plt.plot(hours, grid_list)
    plt.xlabel("Hour")
    plt.ylabel("Grid")
    plt.grid()
    st.pyplot(fig2)

    st.subheader(" Battery SOC")
    fig3 = plt.figure()
    plt.plot(hours, battery_list)
    plt.xlabel("Hour")
    plt.ylabel("SOC")
    plt.grid()
    st.pyplot(fig3)