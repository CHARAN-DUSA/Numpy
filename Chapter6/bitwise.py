import numpy as np 
a = np.array([1,2,3],dtype=np.uint8)
b = np.array([1,4,9],dtype=np.uint8)
bitwise_and = np.bitwise_and(a,b)
print(bitwise_and)

bitwise_or = np.bitwise_or(a,b)
print(bitwise_or)

bitwise_not = np.invert(a)
print(bitwise_not)

bitwise_left = np.left_shift(a,2)
print(bitwise_left)

bitwise_right = np.right_shift(a,2)
print(bitwise_right)