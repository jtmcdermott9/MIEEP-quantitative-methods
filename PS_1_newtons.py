import numpy as np
import matplotlib.pyplot as plt

#Global Variables

MAX_ITER = 1000 #maximum iterations allowed for loops

# Define known variables and parameters
gamma = 0.5
sigma = 3

# Create a 1D array of hours worked values from 0 to 1 with 100 increments
hours = np.linspace(0, 1, 100)

# Define function f(h) - NDArray -> NDArray

def utility(hours):

    return (1-hours) - gamma*(hours**sigma)