import numpy as np
a = np.array([[1,2,3],
              [-1,2,-4],
              [2,-3,-9]])
b = np.array([2,-3,-8])
solution = np.linalg.solve(a,b)
print("Solution :",solution)