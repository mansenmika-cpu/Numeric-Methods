from math import *

#intialize the a
q = 1

#define function
def f(x):
    return (e ** - (0.5 * (x / q) ** 2)) / (q * sqrt(2 * pi))

#Trapizoidal Rule
def trap_rule(b, a):
    h = b - a
    return (h / 2) * (f(a) + f(b))

#simpson's 1/3 Rule
def simp_1_3(b, a):
    h = (b - a) / 2
    return (h / 3) * (f(a) + 4 * f((a + b) / 2) + f(b))

print(trap_rule(q, -q), simp_1_3(q, -q))

