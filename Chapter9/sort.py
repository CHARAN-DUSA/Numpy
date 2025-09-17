import numpy as np 

# ar = np.array([1,2,26,15,41,3])
ar = np.array([
    [1,2,3],
    [26,41,15]
])
# print(np.sort(ar))
print(np.sort(ar,axis=1))


# Argsort : Return an indices that would sort an input array

ar1 = np.array([1,2,3,26,41,15])
print("Before sorting")
print(ar1)
print("After sorting")
print(np.sort(ar1))
print("Showing their index numbers")
print(np.argsort(ar1))


# SearchSort : This function find the index number where the element should inserted to maintain order in a sorted array

ar2 = np.array([1,2,3,26,41,15])
print(np.searchsorted(ar2,47))