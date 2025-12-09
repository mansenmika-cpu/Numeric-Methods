#intialize the function
def f(x):
    return x**2 - 2

#initialize the interval
a = 1.4
b = 1.5

#define p for the code
p = 0

#initialize the number of iterations
number_of_iterations = 12

#Bisection Method logic
for i  in range (1, number_of_iterations + 1):
    p = (a + b) / 2
    if f(p)*f(a) > 0:
        a = p
    if f(p)*f(a) < 0:
        b = p

#Print the root
print(p)