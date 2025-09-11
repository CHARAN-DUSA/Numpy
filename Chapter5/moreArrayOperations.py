
import numpy as np
ar1=([1,2,3,3])

resize = np.resize(ar1,(1))
print(resize)
# Append: Used to add elements at the end of the array
new_ar = np.append(ar1,4)
print(new_ar)


# Insert is used to inserting an element at specific index
insert = np.insert(ar1,2,7)
print(insert)


# Delete is used to delete an element at specific index
delete = np.delete(ar1,1)
print(delete)


# Unique is used to return unique elements in the array
unique = np.unique(ar1)
print(unique)