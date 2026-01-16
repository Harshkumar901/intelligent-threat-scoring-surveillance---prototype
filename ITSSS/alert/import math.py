import math

def truncation_error_exp(x):
    true_value = math.exp(x)          
    approx_value = 1 + x + (x**2)/12  
    error = abs(true_value - approx_value)
    return error


x = 0.5
print("Truncation Error:", truncation_error_exp(x))
