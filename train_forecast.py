import torch
import torch.nn as nn
import pandas as pd
import numpy as np
from forecast_model import CNN_LSTM


df = pd.read_csv("data/final_microgrid_dataset.csv")

data = df["solar"].values / 50.0


seq_length = 6
X, y = [], []

for i in range(len(data) - seq_length):
    X.append(data[i:i+seq_length])
    y.append(data[i+seq_length])

X = np.array(X)
y = np.array(y)

X = torch.tensor(X, dtype=torch.float32).unsqueeze(-1)
y = torch.tensor(y, dtype=torch.float32).unsqueeze(-1)


model = CNN_LSTM()
criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)


for epoch in range(50):   

    optimizer.zero_grad()

    output = model(X)
    loss = criterion(output, y)

    loss.backward()
    optimizer.step()

    print(f"Epoch {epoch+1}, Loss: {loss.item():.4f}")

torch.save(model.state_dict(), "forecast_model.pth")

print("\n Forecast model trained & saved!")