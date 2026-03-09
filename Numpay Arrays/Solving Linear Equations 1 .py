import numpy as np 
Arry1 = np.array([[2,3],[3,1]])    # # Coefficient matrix

Arry2 = np.array([3,8])
solution = np.linalg.solve(Arry1,Arry2)
print("Solution :",solution)
