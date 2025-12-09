#function is x ** 3 + 4 * x ** 2 - 10 = 0

#define a function to find the root
def f(x):
    return 0.5 * (10 - x ** 3) ** 0.5

#initialize the x value
x = 1.5

#initialize number of iteration
number_of_iterations = 100

#fixed point iteration algorithm logic
for i in range(1, number_of_iterations + 1):
    x = f(x)

#Print the root
print(x)