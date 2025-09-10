# Used to create array from existing data
import numpy as np
import pandas as pd
s=pd.Series([1,2,3,4,5])
print(s)
data = [1,2,3,14,4,5,6,7,10]
ar = np.asarray(data)
print(type(ar))
print(ar)