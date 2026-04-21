import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.utils import shuffle
import joblib
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
import glob

base_df = pd.read_csv('gesture_dataset.csv')

user_files = sorted(glob.glob("user*.csv"))

#merge with base csv
if user_files:
    user_dfs = [pd.read_csv(f) for f in user_files]
    user_df  = pd.concat(user_dfs, ignore_index=True)
    user_df  = user_df.reindex(columns=base_df.columns)
    df       = pd.concat([base_df, user_df], ignore_index=True)
    print(f"User samples: {len(user_df)} | New Total: {len(df)}")
    print(f"User files merged: {user_files}")
else:
    df = base_df
    print(f"No user CSVs found. Training on base data only ({len(df)} samples).")

df = shuffle(df, random_state=42)

print(df['label'].value_counts())

x, y = df.loc[:, df.columns != 'label'], df['label']

# train test split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

# validation split
x_train, x_val, y_train, y_val = train_test_split(x_train, y_train, test_size=0.2, random_state=42)

n_random_forest = RandomForestClassifier(   
    max_depth='None',
    max_features="log2",     
    min_samples_leaf=1,  
    n_estimators=400,    
    class_weight="balanced",
    random_state=42,
    n_jobs=1             
)

n_random_forest.fit(x_train, y_train)

# validation set eval
y_val_pred   = n_random_forest.predict(x_val)
val_accuracy = accuracy_score(y_val, y_val_pred)
print("Validation Accuracy:", val_accuracy)

# test set eval
y_test_pred   = n_random_forest.predict(x_test)
test_accuracy = accuracy_score(y_test, y_test_pred)
print("Test Accuracy:", test_accuracy)

cm   = confusion_matrix(y_test, y_test_pred, labels=n_random_forest.classes_)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=n_random_forest.classes_)

fig, ax = plt.subplots(figsize=(8, 6))
disp.plot(ax=ax, xticks_rotation='vertical', cmap='Blues')
plt.title("Gesture Classifier")
plt.tight_layout()
plt.show()

# Save model
joblib.dump(n_random_forest, "gesture_random_forest.pkl")
print("Model saved")