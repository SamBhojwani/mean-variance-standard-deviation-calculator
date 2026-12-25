
from mean_var_std import calculate

# Test the function
print(calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))

# Test invalid input
try:
    calculate([1, 2, 3, 4, 5])
except ValueError as e:
    print(e)
