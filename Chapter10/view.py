import numpy as np 

ar1 = np.array([1,2,3,26,41,15])
mod = ar1[:4]
mod[2] = 9
print(ar1)


ar2 =np.array([
    [1,2,3],
    [4,5,6]
])
view = ar2.T
print(ar2.T)
view[0][1]=26
print(view)


# Reshape
view = ar1.reshape(2,3)
print(view)