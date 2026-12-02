import numpy as np

marks = np.array([45, 78, 90, 56, 78, 90, 32, 67])
print(np.sort(marks))
print(np.unique(marks))
print(marks[marks >= 60])