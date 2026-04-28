import warnings
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

warnings.filterwarnings("ignore", category=UserWarning)

X, y = load_iris(return_X_y=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=4
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

mlp = MLPClassifier(hidden_layer_sizes=(8, 6),
                    max_iter=1000,
                    random_state=42)

mlp.fit(X_train, y_train)

y_pred = mlp.predict(X_test)

print(f"Accuracy: {accuracy_score(y_test, y_pred)}")






from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

X,y=load_iris(return_X_y=True)

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

model=MLPClassifier(hidden_layer_sizes=(5,2),max_iter=1000)

model.fit(X_train,y_train)

print("Accuracy:",model.score(X_test,y_test))