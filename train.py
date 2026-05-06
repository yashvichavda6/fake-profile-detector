import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

data = pd.read_csv("dataset/instagram.csv")

data.columns = data.columns.str.strip().str.lower()

data = data.fillna(0)

X = data[[
    'profile pic',
    'nums/length username',
    'fullname words',
    'nums/length fullname',
    'name==username',
    'description length',
    'external url',
    'private',
    '#posts',
    '#followers',
    '#follows'
]]

y = data['fake']

x_train, x_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

rf = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

lr = LogisticRegression(
    max_iter=2000,
    solver='liblinear'
)

model = VotingClassifier(
    estimators=[('rf', rf), ('lr', lr)],
    voting='soft'
)

model.fit(x_train, y_train)

pred = model.predict(x_test)

print("Accuracy:", accuracy_score(y_test, pred))
print(classification_report(y_test, pred))

pickle.dump(model, open("model.pkl", "wb"))

print("Model saved successfully!")