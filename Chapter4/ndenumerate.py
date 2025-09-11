# Using ndenumerate: The function ndenumerate is similar to nditer but also provides the indices of each element during iteration. This is useful when you need to access both values and corresponding indices

import numpy as np 
arr = np.array([
    [1,2],
    [3,4]
])
for i,v in np.ndenumerate(arr):
    print(i,v)