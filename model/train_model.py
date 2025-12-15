import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

# ===============================
# LOAD DATASET DARI CSV
# ===============================
df = pd.read_csv("data/sleep_dataset.csv")

# ===============================
# PEMISAHAN FITUR & LABEL
# ===============================
X = df.drop("label", axis=1)
y = df["label"]

# ===============================
# TRAIN MODEL MACHINE LEARNING
# ===============================
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
model.fit(X, y)

# ===============================
# SIMPAN MODEL
# ===============================
os.makedirs("model", exist_ok=True)

with open("model/model.pkl", "wb") as file:
    pickle.dump(model, file)

print("✅ Model berhasil dibuat dari data/sleep_dataset.csv")
