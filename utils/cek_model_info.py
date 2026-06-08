import pickle

with open("models/rf_model.pkl", "rb") as f:
    model = pickle.load(f)

print("Jumlah fitur :", model.n_features_in_)

try:
    print("Feature names :", model.feature_names_in_)
except:
    print("Feature names tidak tersedia")