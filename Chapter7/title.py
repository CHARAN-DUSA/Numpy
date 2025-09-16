# Title is used to create a new word with first word as Capital

import numpy as np 

arr = np.array(["charan","cherry","virat"])
print(arr)

new = np.char.add(arr,"kohli") # If we use add() then it will add to every element 
print(new)

new_ar  = np.append(arr,"kohli") #  If we use append() then it will add as new element
print(new_ar)

t_ar = np.char.title(arr)
print(t_ar)
