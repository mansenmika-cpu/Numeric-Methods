from math import *

#intialize the function
def f(x):
    return 2 * sin(x) - (x ** 2) / 10

#intialize the interval
xl = 0
xu = 4

#find R
R = (sqrt(5) - 1) / 2

#define x_opt for the code
x_opt = 0

#initialize number of iterations
number_of_iterations = 21

#Golden Section Search logic
for i in range(1, number_of_iterations + 1):
    d = R * (xu - xl)
    x1 = xl + d
    x2 = xu - d
    if f(x1) > f(x2):
        xl = x2
        x_opt = xl
    if f(x2) > f(x1):
        xu = x1
        x_opt = xu

#print the maximum point
print(x_opt)
