import pickle

with open("models/rf_model.pkl", "rb") as f:
    rf_model = pickle.load(f)

with open("models/kmeans_model.pkl", "rb") as f:
    kmeans_model = pickle.load(f)

with open("models/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("models/label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

print("Random Forest :", type(rf_model))
print("KMeans        :", type(kmeans_model))
print("Scaler        :", type(scaler))
print("Label Encoder :", type(label_encoder))