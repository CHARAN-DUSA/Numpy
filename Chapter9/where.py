import numpy as np 

ar1 = np.array([1,2,3,26,41,15])

print(np.where(ar1>4))  # It returns index numbers
print(np.argwhere(ar1>3))  # It return 2-D index numbers