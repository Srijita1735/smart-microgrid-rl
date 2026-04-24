import torch
import torch.nn as nn


class CNN_LSTM(nn.Module):
    def __init__(self):
        super(CNN_LSTM, self).__init__()

        self.cnn = nn.Conv1d(1, 16, kernel_size=3)
        self.lstm = nn.LSTM(16, 32, batch_first=True)
        self.fc = nn.Linear(32, 1)

    def forward(self, x):
        x = x.permute(0, 2, 1)
        x = self.cnn(x)

        x = x.permute(0, 2, 1)
        _, (h, _) = self.lstm(x)

        return self.fc(h[-1])