# It is used to add two or more arrys, at a specified axis

import numpy as np 
# ar1=([1,2,3,4])
# ar2=([5,6,7,8])

# new_ar=np.concatenate((ar1,ar2),axis=0)
# print(new_ar)


ar1 = np.array([
    [1,2,3],
    [4,5,6]
])


ar2 = np.array([
    [10,20,30],
    [40,50,60]
])

new_ar = np.concatenate((ar1,ar2),axis=0)
print(new_ar)
