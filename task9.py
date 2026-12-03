from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

digits = load_digits()
x = digits.data
y = digits.target
X_train, X_test, Y_train, Y_test = train_test_split(x, y, test_size=0.2, stratify=y, random_state=144)

modelka = SVC().fit(X_train, Y_train)
print(modelka.score(X_test, Y_test))
