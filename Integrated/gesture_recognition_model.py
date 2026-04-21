import cv2
import time
import numpy as np
import pandas as pd
from sklearn.model_selection import GridSearchCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.utils import shuffle
import joblib
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

df = pd.read_csv('gesture_dataset_test2.csv')

#We need to try to get the same amount of samples of each gesture
print(df['label'].value_counts())

#x has all the values that are not the label and y contains the label
x, y = df.loc[: , df.columns != 'label'], df['label']

#train test split
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

#validation split 
x_train, x_val, y_train, y_val = train_test_split(x_train, y_train, test_size=0.2, random_state=42)

#parameter tunning  
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth' : [3, 5, 10, 20, None],
    'max_features': ["sqrt", "log2", None],
    'min_samples_leaf': [1,2,3],
    'class_weight': ['balanced', None]
}

random_forest = RandomForestClassifier(random_state = 42)

grid_search = GridSearchCV(random_forest, param_grid, cv = 10, scoring = 'accuracy', n_jobs=-1, verbose =2)
grid_search.fit(x_train, y_train)

params = grid_search.best_params_

print("Best parameters: ", grid_search.best_params_)
print("Best Score: ", grid_search.best_score_)

#model 
n_random_forest = grid_search.best_estimator_

#validation set eval 
y_val_pred = n_random_forest.predict(x_val)

val_accuracy = accuracy_score(y_val, y_val_pred)

print("Accuracy:", val_accuracy)

#test set eval
y_test_pred = n_random_forest.predict(x_test)

test_accuracy = accuracy_score(y_test, y_test_pred)

cm = confusion_matrix(y_test, y_test_pred, labels=n_random_forest.classes_)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=n_random_forest.classes_)

fig, ax = plt.subplots(figsize=(8, 6))
disp.plot(ax=ax, xticks_rotation='vertical', cmap='Blues')
plt.title("Gesture Classifier")
plt.tight_layout()
plt.show()

#Save model
joblib.dump(n_random_forest, "gesture_random_forest.pkl")
print("Model saved")