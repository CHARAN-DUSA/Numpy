import numpy as np 

# ar = np.array([1,2,3,4,5])
# print(ar)
ar = np.array([
    [1,2],
    [3,4]
])
for i in ar:
    # if (i%2==0):
    for x in i:
        print(x)

# If we had a multi - dimensional array you need to use nested loops to print all the elements
