
import math


x = [1,2,3,4,5,6]
y = [0,0,0,1,1,1]

w = 1
b = -3.5
learning_rate = 0.01

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

def predict_probability(x_value):
    z = w*x_value + b
    probability = sigmoid(z)
    return probability

def predict_class(x_value):
    if predict_probability(x_value) >= 0.5:
        return 1
    else:
        return 0 
    
def binary_cross_entropy(y_value, probability):
    return -(y_value * math.log(probability)+ (1 - y_value) * math.log(1-probability))

def calculate_bce(w, b):
    losses = []
    for x_value, y_value in zip(x, y):
        z = w * x_value + b
        probability = sigmoid(z)
        loss = binary_cross_entropy(y_value, probability)
        losses.append(loss)
    return sum(losses) / len(losses)

initial_loss = calculate_bce(w, b)

## training loop
for epoch in range(100):
    total_gradient_b = 0
    total_gradient_w = 0
    for x_value, y_value in zip(x, y):
      z = w * x_value + b
      probability = sigmoid(z)
      error = probability - y_value
      contribution_w = error * x_value
      contribution_b = error
      total_gradient_w += contribution_w
      total_gradient_b += contribution_b

    gradient_w = total_gradient_w / len(y)
    gradient_b = total_gradient_b / len(y)
    w = w - learning_rate * gradient_w
    b = b - learning_rate * gradient_b

final_loss = calculate_bce(w, b)

print("Initial loss:", initial_loss)
print("Final loss:", final_loss)
print("Final w:", w)
print("Final b:", b)


correct = 0
for x_value, y_value in zip(x, y):
    prediction = predict_class(x_value)
    if prediction == y_value:
        correct += 1
    print("hours are: ", x_value)
    print("prediction is: ", prediction)
    print("actual is: ", y_value)

accuracy = correct / len(y) * 100
print("accuracy is: ",accuracy)