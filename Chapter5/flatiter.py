# It return flatiter object that used to iterate array elements (1D or multi-dimensional)

import numpy as np 

ar = np.array([
    [1,2,3],
    [4,5,6]
])

new_ar= ar.flat
for i in new_ar:
    print(i)