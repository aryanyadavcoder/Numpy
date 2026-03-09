import numpy as np
matrix = np.array([[1,2,3],
                   [4,5,6],
                   [7,8,9]])
print(matrix[0])        # [1 2 3] - First row
print(matrix[:, 0])    # [1 4 7] - First column
print(matrix[1, 2])    # 6 - Row 1, Column 2
print(matrix[0:2, 0:2])# [[1 2], [4 5]] - Sub matrix
