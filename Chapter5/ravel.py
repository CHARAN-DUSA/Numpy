# It is used to convet multi-dimensional array to 1D, it didnt return new array from original array.
# It view of original array. Any changes in ravel array, it will affect original array.

import numpy as np 
ar = np.array([
    [1,2,3],
    [4,5,6]
])

new_ar=ar.ravel()
new_ar[1]=10
print(new_ar)
print(ar)

