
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
    if any(label not in (0, 1) for label in y):
        raise ValueError("Labels must be binary (0 or 1)")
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


if __name__ == "__main__":
    original_w, original_b = w, b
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

    predictions = [predict_probability(x_value) for x_value in x]
    evaluation, accuracy = evaluate_predictions(y, predictions, threshold)
    print("Training accuracy (%):", accuracy)
    print("Original w:", original_w, "Final w:", w)
    print("Original b:", original_b, "Final b:", b)
