import numpy as np

# creating arrays from python lists as 1d array
arr = np.array([1, 5, 7, 0, 17])
print(arr)

# creating arrays from python lists of list as 2d array
arr2 = np.array([[12, 67, 32], [0, 23, 56]])
print(arr2)

# Zeros array [row, col]
zero_array = np.zeros((3, 2))
print(zero_array)

# Ones array 
ones_array = np.ones((4, 3))
print(ones_array) 

# constant / full array (shapes(row, col), value)
constant_arr = np.full((3, 4), 12)
print(constant_arr)

# identity array
identity_array = np.eye(3)
print(identity_array)

# range array
range_arr = np.arange(0, 10, 2)
print(range_arr)

# linespace array (start, end, Piece)
lines = np.linspace(0, 10, 5)
print(lines)