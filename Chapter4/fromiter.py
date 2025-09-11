import numpy as np
lst = [1,2,3,4,5,6]
print(type(lst))
ar = np.fromiter(lst,dtype=int)
print(ar)
print(type(ar))


import numpy as np

# create array from iterable (e.g., range)
arr = np.fromiter(range(1, 9), dtype=np.int32)

print(arr)
