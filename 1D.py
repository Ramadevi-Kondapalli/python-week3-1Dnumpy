import numpy as np
my_list=[10,20,30,40,50]
array=np.array(my_list)
print("array:",array)
print("size:",array.size)
print("dimension:",array.ndim)
print("shape:",array.shape)
print("data type:",array.dtype)
print("elements:")
for ele in array:
    print(ele)