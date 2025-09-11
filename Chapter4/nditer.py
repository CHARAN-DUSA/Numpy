# Using nditer allows you to iterate over arrays with more flexibility, especially for multi-dimensional arrays
# If we want to access elements in multi-dimensional we need to use nested loops
# But here nditer is an alternative for those approach

import numpy as np 
arr = np.array([
    [1,2],
    [3,4]
])
for i in np.nditer(arr,order = "C"): # Order ="F"
    print(i)

# If we use Order="C" it iterates row by row and if we use Order="F" it iterates column by column