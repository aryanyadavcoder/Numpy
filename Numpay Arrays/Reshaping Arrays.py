import numpy as np
a = np.array([1,2,3,4,5,6,7,8,9,10])
b = a.reshape(5,2)
c = a.reshape(2,5,1)
d = a.reshape(2,-1)
e = a.reshape(-1,5)

print(a,b,c,d,e)
