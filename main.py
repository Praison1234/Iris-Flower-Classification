from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score

iris = load_iris()

X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model.fit(X_train, y_train)

print("Model trained successfully!")

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Actual labels:", y_test)
print("Predicted labels:", y_pred)
print(f"Model accuracy: {accuracy * 100:.2f}%")

new_flower = [[5.1, 3.5, 1.4, 0.2]]

prediction = model.predict(new_flower)

species = iris.target_names[prediction[0]]

print("\nNew flower prediction:", species)