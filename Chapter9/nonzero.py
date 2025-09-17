import numpy as np 

ar1 = np.array([1,2,3,26,41,15])

print(np.count_nonzero(ar1))
print(np.nonzero(ar1))  # It will return an index number of non zero element