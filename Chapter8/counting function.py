import numpy as np 

a = np.array([1,2,3,4,5,6,0,0,2,6])

print(np.count_nonzero(a))
print(np.unique(a))
print(np.bincount(a))
print(np.sum(a))
print(np.cumsum(a))
print(np.prod(a))
print(np.cumprod(a))