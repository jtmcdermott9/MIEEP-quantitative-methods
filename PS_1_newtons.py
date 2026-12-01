import numpy as np
import matplotlib.pyplot as plt

#Global Variables

MAX_ITER = 1000 #maximum iterations allowed for loops

# Define known variables and parameters
gamma = 0.5
sigma = 3
h = 10**-8 # small value parameter for numerical estimation of derivatives

# Create a 1D array of hours worked values from 0 to 1 with 100 increments
hours = np.linspace(0, 1, 100)

# Define function f(h) - based on our optimality condition

def optimality(hours):

    return (1-hours) - gamma*(hours**sigma)

# Define a function that approximates f'(x) of a function using difference quotient

def derivative_dq(function, x):

    return (function((x + h)) - function(x)) / h


# Define a function that approximates f'(x) of a function with the central difference method

def derivative_cd(function, x):

    return (function(x+h) - function(x-h)) / (2*h)

def newtons(function, guess):
    x = guess
    i = 0
    while i < MAX_ITER:
        if abs(function(x)) < h:
            return x
        else:
            x = (-function(x) / derivative_cd(function, x)) + x
            i += 1

print(f'difference quotient: {derivative_dq(optimality, 0.5)}')
print(f'central difference: {derivative_cd(optimality,0.5)}')

print(f'Newtons Method for initial guess 0.1: {newtons(optimality,0.1)}')

# !TODO: Implement error handling
# !TODO: Add graphical visualization of Netwon's method