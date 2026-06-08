import pandas as pd
import pickle
from sklearn.metrics import accuracy_score

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("data/crop_clean.csv")

# Gunakan hanya 7 fitur asli
X = df[
    [
        "N",
        "P",
        "K",
        "temperature",
        "humidity",
        "ph",
        "rainfall"
    ]
]

y = df["label"]

# =========================
# LOAD MODEL
# =========================

with open("models/rf_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/label_encoder.pkl", "rb") as f:
    le = pickle.load(f)

# =========================
# ENCODE LABEL
# =========================

y_encoded = le.transform(y)

# =========================
# PREDIKSI
# =========================

y_pred = model.predict(X)

# =========================
# HITUNG AKURASI
# =========================

acc = accuracy_score(y_encoded, y_pred)

print(f"Accuracy: {acc:.4f}")
print(f"Accuracy (%): {acc*100:.2f}%")