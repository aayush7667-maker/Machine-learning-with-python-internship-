import numpy as np 

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.concatenate((a, b))) #Concatenating 1D-array 

c = np.array([
    [1, 2],
    [3, 4]
])

d = np.array([
    [5, 6],
    [7, 8]
])
print(np.concatenate((c, d), axis=0))
print(np.concatenate((c, d), axis=1))