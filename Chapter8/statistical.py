import numpy as np 
from scipy import stats

a = np.array([1,2,2,4,5,6])
print(np.mean(a))
print(np.median(a))
# print(np.mode(a)) # We cannot directly calculate mode here so we use
mode_result = stats.mode(a, keepdims=True)
print("Mode:", mode_result.mode[0])
print(np.min(a))
print(np.max(a))
print(np.sum(a))
print(np.prod(a))
print(np.argmin(a))
print(np.argmax(a))
