import pickle
import pandas as pd

with open("models/rf_model.pkl", "rb") as f:
    model = pickle.load(f)

data = pd.DataFrame(
    [[90, 42, 43, 20.879744, 82.002744, 6.502985, 20.293554]],
    columns=[
        "N",
        "P",
        "K",
        "temperature",
        "humidity",
        "ph",
        "rainfall"
    ]
)

hasil = model.predict(data)

print("Raw Prediction:", hasil)