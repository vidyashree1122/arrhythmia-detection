import joblib
from sklearn.tree import DecisionTreeClassifier

# Simulated ECG dataset: (heart_rate, label)
# label: 0 = Normal, 1 = Bradycardia, 2 = Tachycardia
X = [[70], [72], [65], [62], [90], [95], [120], [130], [40], [50]]
y = [0, 0, 0, 1, 2, 2, 2, 2, 1, 1]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
joblib.dump(model, "ecg_model.pkl")
print("✅ Model trained and saved as ecg_model.pkl")
