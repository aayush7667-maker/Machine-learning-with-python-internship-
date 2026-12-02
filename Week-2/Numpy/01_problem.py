import numpy as np

a = np.array([10, 25, 30, 45, 50, 65, 80])
print(a > 40)
print(a[a > 40])
print(a[a < 30])
print(a[a == 50])
print(a[(a > 20) & (a < 70)])