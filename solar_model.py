import pandas as pd

df = pd.read_csv("data/final_microgrid_dataset.csv")


def get_solar(hour):

    hour = int(hour) % len(df)

    return df.iloc[hour]["solar"]