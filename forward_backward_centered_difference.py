from math import *

#define the function
def f(x):
    return (e ** -x ** 2 / 2) / sqrt(2 * pi)

#initialize the step sizes
t = 0.2
h = 0.002

#define forward difference method
def forward_difference_method(x):
    return (f(x + h) - f(x)) / h

#define backward difference method
def backward_difference_method(x):
    return (f(x) - f(x - h)) / h

#define centered difference method
def centered_difference_method(x):
    return (f(x + h) - f(x - h)) / (2 * h)

#call the formulas
for i in range (-10, 12, int(t * 10)):
    x = i / 10
    print(x,forward_difference_method(x),backward_difference_method(x),centered_difference_method(x))
