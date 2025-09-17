# np.where() return elements from one or more arrays based on a boolean mask

import numpy as np 

ar1 = np.array([1,2,3,26,41,15])
print(np.where(ar1>3,ar1,0))  # Number less than the condition replaces as zero


# Extract filtration : Return elements of an array that satisfies the given condition
print(np.extract(ar1!=3,ar1))


# np.compress() where filters an array based on boolean mask
print(np.compress(ar1<3,ar1))