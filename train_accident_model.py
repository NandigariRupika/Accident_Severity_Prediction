import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, confusion_matrix,
    classification_report, roc_curve,
    auc, f1_score, log_loss
)
from sklearn.preprocessing import StandardScaler
from catboost import CatBoostClassifier

# Load Dataset
df = pd.read_csv('Road_Accidents.csv')
df.rename(columns={'Label': 'label'}, inplace=True)

# Features
X = df[[
    'Traffic_Rules_Viaolation',
    'Vechile_Load',
    'Road_Surface',
    'Weather_Conditions',
    'Person_Type',
    'Age',
    'Type_of_Vehicle'
]]

y = df['label']  # Binary

X = pd.get_dummies(X)
joblib.dump(X.columns, "accident_columns.pkl")

scaler = StandardScaler()
X = scaler.fit_transform(X)
joblib.dump(scaler, "accident_scaler.pkl")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=42
)

# Model
model = CatBoostClassifier(
    iterations=600,
    depth=8,
    learning_rate=0.05,
    auto_class_weights='Balanced',
    verbose=200
)

model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)

# Metrics
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
loss = log_loss(y_test, y_prob)

print("Accuracy:", accuracy * 100)
print("F1 Score:", f1)
print("Log Loss:", loss)
print(classification_report(y_test, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure()
sns.heatmap(cm, annot=True, fmt='d')
plt.title("Accident Model Confusion Matrix")
plt.savefig("accident_confusion_matrix.png")
plt.close()

# ROC Curve
fpr, tpr, _ = roc_curve(y_test, y_prob[:,1])
roc_auc = auc(fpr, tpr)

plt.figure()
plt.plot(fpr, tpr, label=f"AUC = {roc_auc:.2f}")
plt.plot([0,1], [0,1], 'k--')
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Accident Model ROC Curve")
plt.legend()
plt.savefig("accident_roc_curve.png")
plt.close()

joblib.dump(model, "accident_model.pkl")

print("Accident model trained and saved.")