import numpy as np 
ar = np.linspace(-5,5,num=10,endpoint=False) # If we add endpoint the decimal spaces were removed
ar1 = np.linspace(-5,5,num=10,endpoint=False,dtype=np.int32) # By using int we can get the output in integers only

print(ar)
print(ar1)