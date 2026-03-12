import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# ===============================
# 1. Load Dataset
# ===============================

data = pd.read_csv("dataset/Rainfall.csv")

# Clean column names
data.columns = data.columns.str.strip()

print("Dataset Shape:", data.shape)


# ===============================
# 2. Data Preprocessing
# ===============================

# Convert rainfall column (yes/no) → (1/0)
data["rainfall"] = data["rainfall"].map({
    "yes": 1,
    "no": 0,
    "Yes": 1,
    "No": 0
})

# Drop missing values
data = data.dropna()

print("Dataset Shape after cleaning:", data.shape)


# ===============================
# 3. Feature / Target Split
# ===============================

X = data.drop("rainfall", axis=1)
y = data["rainfall"]


# ===============================
# 4. Train Test Split
# ===============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# ===============================
# 5. Model Training
# ===============================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# ===============================
# 6. Model Evaluation
# ===============================

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", accuracy)


# ===============================
# 7. Save Model
# ===============================

with open("models/rainfall_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")