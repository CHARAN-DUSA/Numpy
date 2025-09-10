import numpy as np
ar = np.array([1,2,3,4,5])
ar1 = np.array([
    [1,2],
    [3,4]

])
# ndarray.reshape
# ndarray.sum
# ndarray.max
# ndarray.min
# ndarray.mean
# ndarray.argmax
# ndarray.argmin

print(ar.reshape(1,5))
print(ar.mean())
print(ar.min(axis=0))
print(ar.argmin())
print(ar.argmax())