import math
import random

class Neuron:
    def __init__(self, weights: list[float], bias: float, activation: str = "linear"):
        self.weights = weights
        self.bias = bias
        self.activation = activation
    
    def eval(self, values: list[float]):
        if len(self.weights) != len(values):
            raise ValueError("mismatch in neuron inputs and weights")
        result = 0
        for value, weight in zip(values, self.weights):
            result += value*weight
        result += self.bias
        return max(result, 0) if self.activation == "ReLU" else result

class Layer:
    def __init__(self, neurons: list[Neuron]):
        self.neurons = neurons
    
    def eval(self, values: list[float]):
        return [neuron.eval(values) for neuron in self.neurons]

class Neural_Network:
    def __init__(self, layers: list[Layer]):
        self.layers = layers
    
    def eval(self, values: list[float]):
        output = values
        for layer in self.layers:
            output = layer.eval(output)
        return output
    
    def predict(self, values: list[float]):
        output = self.eval(values)
        best_idx = 0
        for i in range(1, len(output)):
            if output[i] > output[best_idx]:
                best_idx = i
        return best_idx

    def deep_copy(self):
        return Neural_Network([Layer([Neuron([weight for weight in neuron.weights], neuron.bias, neuron.activation) for neuron in layer.neurons]) for layer in self.layers])

    def mutate(self, rate, strength):
        for layer in self.layers:
            for neuron in layer.neurons:
                for i in range(len(neuron.weights)):
                    if random.random() < rate:
                        neuron.weights[i] += random.gauss(0, strength)
                if random.random() < rate:
                    neuron.bias += random.gauss(0, strength)

def random_layer(layer_size: int, inputs_size, activation):
    return Layer([Neuron([random.gauss(0, math.sqrt(2/inputs_size)) for _ in range(inputs_size)], 0, activation) for _ in range(layer_size)])

def make_random_network(layer_sizes: list[int], hidden_activation="ReLU", output_activation="linear"):
    layers = []
    for l in range(len(layer_sizes) - 1):
        in_size  = layer_sizes[l]
        out_size = layer_sizes[l + 1]
        is_last  = (l == len(layer_sizes) - 2)
        activation = output_activation if is_last else hidden_activation
        layers.append(random_layer(out_size, in_size, activation))
    return Neural_Network(layers)

