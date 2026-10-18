
import math


x = [1,2,3,4,5,6]
y = [0,0,0,1,1,1]

w = 1
b = -3.5
threshold = 0.5
learning_rate = 0.01


def evaluate_predictions(y, predictions, threshold):
    if len(predictions) != len(y):
      raise ValueError("Lists must be equal length")
    if len(y) == 0:
        raise ValueError("Lists must contain items")
    for i in predictions:
        if 0 > i or 1 < i:
            raise ValueError("prediction not in accepted range")
    if 0 > threshold or 1 < threshold:
        raise ValueError("Threshold must be in range of 0 - 1")
    
    evaluation = []
    accurate = 0
    for y_value, prediction in zip(y, predictions):
        if prediction >= threshold:
           class1 = 1
        else:
           class1 = 0

        if class1 == y_value:
           evaluation.append(True)
           accurate += 1
        else:
           evaluation.append(False)
    accuracy = (accurate / len(evaluation)) * 100
    return evaluation, accuracy
    

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

def predict_probability(x_value):
    z = w*x_value + b
    probability = sigmoid(z)
    return probability

def predict_class(x_value):
    if predict_probability(x_value) >= threshold:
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

## training weight and bias loop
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


"""old accuracy loop
# correct = 0
# for x_value, y_value in zip(x, y):
#     prediction = predict_class(x_value)
#     if prediction == y_value:
#         correct += 1
#     print("hours are: ", x_value)
#     print("prediction is: ", prediction)
#     print("actual is: ", y_value)

# accuracy = correct / len(y) * 100
# print("accuracy is: ",accuracy)"""


#calculating predictions
predictions = []
for x_value in x:
    predictions.append(predict_probability(x_value))


original_w = w
original_b = b

print(evaluate_predictions([0, 2], [0.2, 0.8], 0.5))

print("orignial w was:", original_w , "   new w is: ", w)
print("orignial b was:", original_b , "   new b is: ", b)


