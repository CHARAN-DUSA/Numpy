import numpy as np 

arr = np.array(["      charan","cherry        ","virat"])
new_ar = np.char.strip(arr)  # Strip() used to remove extra spaces from beginning and the end
print(new_ar)
new_split = np.char.split(arr,"a")  # Split the element whenever a character appears
print(new_split)

join = np.char.join("*",arr)
print(join)  # Used to add any extra tag in between two letters in an element