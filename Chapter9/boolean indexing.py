# Boolean Indexing: This method creates an array byb creating a Boolean mask that selects elements based on a given condition

import numpy as np
ar1 = np.array([1,2,3,26,41,15])

# print(ar1[ar1>4])
mask = ar1>4
print(ar1[mask])