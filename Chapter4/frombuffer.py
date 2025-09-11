import numpy as np

# create a bytes buffer
buf = b'\x01\x04\x05\x09'

# interpret the buffer as int32 array
arr = np.frombuffer(buf, dtype=np.uint8)

print("Array from buffer:", arr)


# Use arange() if you know the step.

# Use linspace() if you know the number of points.

# Use fromiter() if you already have a generator/iterable.

# Use frombuffer() if you need to interpret raw binary data.