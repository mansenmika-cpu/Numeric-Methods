from math import *

#initial value of x
x = 5

#the function is x ** 2 - 2

#Newton's method function
def f(x):
    return x ** 2 -2

#calculate derivative value
def f_prime(x):
    return 2 * x

#intialize the number of iterations
number_of_iterations = 100

#Newton's method logic
for i in range (1, number_of_iterations + 1):
    x = x - f(x) / f_prime(x)

#print the root
print(x)




