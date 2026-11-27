import math
import random

class Neuron:
    def __init__(self, weights: list[float], bias: float):
        self.weights = weights
        self.bias = bias
    
    def eval(self, values: list[float]):
        if len(self.weights) != len(values):
            raise ValueError("mismatch in neuron inputs and weights")
        result = 0
        for value, weight in zip(values, self.weights):
            result += value*weight
        result += self.bias
        return result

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
        return values.index(max(output))


