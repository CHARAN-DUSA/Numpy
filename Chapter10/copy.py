import numpy as np 

ar1 = np.array([1,2,3,26,41,15])
ar2=ar1
ar2[0]=99
print(ar2)


# Fancy indexing
indices = [1,3]
cpy = ar1[indices]
print(cpy)


# Boolean indexing
cond = ar1>3
cpy = ar1[cond]
print(cpy)