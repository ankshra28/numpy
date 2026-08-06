#find the element by its position 
import numpy as np
#1D array
var1=np.array([1,2,3,4])
print(var1[2])
print()
print(var1[-1])
# give indextion number 

print()

#2D array
var2=np.array([[1,5,6],[8,9,2]])
print(var2[1,2])


print()
#3D array
var3=np.array([[[1,2],[7,6]]])
print(var3.ndim)
print(var3[0,1,1])