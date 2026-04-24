import numpy as np
import pandas as pd
from keras.models import Sequential
from keras.layers import LSTM, Dense

df = pd.read_csv("data/final_microgrid_dataset.csv")

solar_data = df["solar"].values.reshape(-1, 1)

X = []
y = []

for i in range(len(solar_data) - 3):
    X.append(solar_data[i:i+3])
    y.append(solar_data[i+3])

X = np.array(X)
y = np.array(y)

model = Sequential()
model.add(LSTM(50, activation='relu', input_shape=(3, 1)))
model.add(Dense(1))

model.compile(optimizer='adam', loss='mse')

model.fit(X, y, epochs=50, verbose=0)


def predict_solar(last_3_hours):
    last_3_hours = np.array(last_3_hours).reshape(1, 3, 1)
    return model.predict(last_3_hours, verbose=0)[0][0]