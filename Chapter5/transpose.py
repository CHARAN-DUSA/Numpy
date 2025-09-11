# Used to transpose your array from row to col and col to row

import numpy as np 
ar1 = np.array([
    [1,2,3],
    [4,5,6]
])

# print(ar1.T) #This is also a way to use Transpose
new_ar = np.transpose(ar1)
print(new_ar)