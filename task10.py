
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

df = pd.read_csv("winequality-red.csv")

X = df.drop(columns=["quality"])
y_bin = (df["quality"] >= 6).astype(int)

X_train, X_test, y_train, y_test = train_test_split(
    X, y_bin, test_size=0.2, stratify=y_bin, random_state=42 )

clf = HistGradientBoostingClassifier(random_state=42)
clf.fit(X_train, y_train)
preds = clf.predict(X_test)

print(f"Binary Test Accuracy: {accuracy_score(y_test, preds):.4f}")