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
from sklearn.preprocessing import StandardScaler, label_binarize
from catboost import CatBoostClassifier

df = pd.read_csv('Road_Accidents.csv')
df.rename(columns={'Label': 'label'}, inplace=True)

# Keep only accidents
df = df[df['label'] == 1]

def assign_severity(row):
    score = 0
    if row['Person_Type'] == 'Pedestrian':
        score += 3
    if int(row['Age']) > 60:
        score += 2
    if row['Type_of_Vehicle'] == 'Two Wheeler':
        score += 2
    if row['Traffic_Rules_Viaolation'] == 'Over Speeding':
        score += 2
    if row['Road_Surface'] == 'Wet':
        score += 1

    if score >= 5:
        return 3
    elif score >= 3:
        return 2
    else:
        return 1

df['Severity'] = df.apply(assign_severity, axis=1)

X = df[[
    'Traffic_Rules_Viaolation',
    'Vechile_Load',
    'Road_Surface',
    'Weather_Conditions',
    'Person_Type',
    'Age',
    'Type_of_Vehicle'
]]

y = df['Severity']

X = pd.get_dummies(X)
joblib.dump(X.columns, "severity_columns.pkl")

scaler = StandardScaler()
X = scaler.fit_transform(X)
joblib.dump(scaler, "severity_scaler.pkl")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=42
)

model = CatBoostClassifier(
    iterations=800,
    depth=8,
    learning_rate=0.05,
    verbose=200
)

model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)

accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred, average='weighted')
loss = log_loss(y_test, y_prob)

print("Severity Accuracy:", accuracy * 100)
print("Severity F1 Score:", f1)
print("Severity Log Loss:", loss)
print(classification_report(y_test, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure()
sns.heatmap(cm, annot=True, fmt='d')
plt.title("Severity Confusion Matrix")
plt.savefig("severity_confusion_matrix.png")
plt.close()

# Multi-class ROC
classes = [1,2,3]
y_test_bin = label_binarize(y_test, classes=classes)

plt.figure()
for i in range(len(classes)):
    fpr, tpr, _ = roc_curve(y_test_bin[:,i], y_prob[:,i])
    roc_auc = auc(fpr, tpr)
    plt.plot(fpr, tpr, label=f"Class {classes[i]} AUC={roc_auc:.2f}")

plt.plot([0,1], [0,1], 'k--')
plt.xlabel("FPR")
plt.ylabel("TPR")
plt.title("Severity ROC Curve")
plt.legend()
plt.savefig("severity_roc_curve.png")
plt.close()

joblib.dump(model, "severity_model.pkl")

print("Severity model trained and saved.")