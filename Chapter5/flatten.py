# It is used to convert multi-dimensional to 1D, and create new array from original array

import numpy as np 
ar = np.array([
    [1,2,3],
    [4,5,6]
])

new_ar=ar.flatten()
print(new_ar)

ar[0][1]=26
print(ar)
