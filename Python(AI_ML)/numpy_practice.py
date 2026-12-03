# Population Count in BD

# Using list -> Manual loop
population = [2343, 7987, 2323, 9873, 1210, 3422]

total = 0
for pop in population:
    total += pop

avarage = total/len(population)
print(f"List Avarage: {avarage}")

# Using Numpy
import numpy as np

population_np = np.array(population)
avarage_np = np.mean(population_np)
print(f"Numpy Avarage: {avarage_np}")


type_array  = np.array([2, 3, 4, 5, 6, 7])
print(type(np))

# Checking array

array_data = [2, 3, 4, "srting", 5, 6, 7]
print(array_data)

# np_data = np.array([2, 3, "string", 4, 5, 6, 7])
# print(np_data)


# data type in numpy array

numbers= np.array([1, 5, 3.4, 6, 7], dtype=int)
print(numbers)

# More than one array it's call 2d array
array_2d = np.array([[2, 5, 7],
                     [9, 11, 13]])
print(array_2d.shape)
print(array_2d)

# More than one array it's call 3d array
array_3d = np.array([[[1, 3, 6, 9, 7], [11, 13, 15, 17, 7]],
                   [[19, 21, 23, 26, 0], [29, 31, 33, 36, 0]]])
print(array_3d)
print(array_3d.shape)