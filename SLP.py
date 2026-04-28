import numpy as np
class SingleLayerPerceptron:
    def __init__(self, input_size):
        self.weights, self.bias = np.zeros(input_size), 0

    def predict(self, inputs):
        return (np.dot(inputs, self.weights) + self.bias >= 0).astype(int)

    def train(self, inputs, labels, lr=0.1, epochs=100):
        for epoch in range(epochs):
            error = labels - self.predict(inputs)
            self.weights += lr * np.dot(inputs.T, error)
            self.bias += lr * error.sum()
            print(f"Epoch {epoch + 1}/{epochs}, Accuracy: {np.mean(error == 0):.2%}")

if __name__ == "__main__":
    np.random.seed(42)
    inputs = np.random.rand(100, 2)
    labels = np.random.randint(2, size=100)

perceptron = SingleLayerPerceptron(2)
perceptron.train(inputs, labels, lr=0.1, epochs=100)



