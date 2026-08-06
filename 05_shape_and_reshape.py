#find the shaoe of the array
import numpy as np
var1=np.array([1,2,3,4])
print(var1)
print(var1.shape)


print()

# multidimention
var2=np.array([1,2,3],ndmin=4)
print(var2.ndim)
print(var2.shape)



#convsrt 1d to 2d

var3=np.array([1,2,3,4,5,6])
x=var3.reshape(3,2)
print(x)
print(x.ndim)



# 3d array
var5=np.array([1,2,3,4,5,6,7,8])
print(var5)
y=var5.reshape(2,2,2)
print()
print(y)
print(y.ndim)


# # #convert multidimention to 1D

var6=np.array([[[1,2],[1,2],[1,2]]])
print(var6)
print(var6.ndim)
print()
one=var6.reshape(-1)
print(one)