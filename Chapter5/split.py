# It is used to split numpy array into multiple subarray

import numpy as np 
ar1 = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
subarray = np.split(ar1,4)
print(subarray)
for i in subarray:
    for j in i:
        print(j)