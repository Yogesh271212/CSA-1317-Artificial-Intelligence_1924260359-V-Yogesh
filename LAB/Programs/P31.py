# P31: K-Nearest Neighbors (KNN) Algorithm for Classification

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Load the Iris dataset
iris = load_iris()
X, y = iris.data, iris.target

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Initialize and train KNN classifier (k=3)
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)

# Make predictions and evaluate accuracy
y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"KNN Model Accuracy: {accuracy * 100:.2f}%")

# Test with a single new sample
sample = [[5.1, 3.5, 1.4, 0.2]]
predicted_class = knn.predict(sample)[0]
print(f"Sample {sample[0]} predicted as: {iris.target_names[predicted_class]}")
