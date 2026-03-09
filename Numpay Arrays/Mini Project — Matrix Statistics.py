import numpy as np
matrix = np.random.randint(1, 100, (5, 5))
print("Matrix:\n", matrix)
print("Mean:", np.mean(matrix))
print("Row-wise Mean:", np.mean(matrix, axis=1))
print("Column-wise Mean:", np.mean(matrix, axis=0))
