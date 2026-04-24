import torch
from forecast_model import CNN_LSTM

model = CNN_LSTM()
model.load_state_dict(torch.load("forecast_model.pth"))
model.eval()

def predict_solar(sequence):
    sequence = torch.tensor(sequence, dtype=torch.float32).unsqueeze(0).unsqueeze(-1)

    with torch.no_grad():
        pred = model(sequence)

    return pred.item() * 50  # scale back