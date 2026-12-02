import numpy as np 
marks = np.array([45, 70, 82, 55])

print(np.where(marks >= 60, "Pass", "Fail"))