import numpy as np
# Transpose
var=np.matrix([[1,2,3],[4,5,6]])
print(var.shape)
print()
print(np.transpose(var))
# another way
print(var.T)


# row into column
print(np.swapaxes(var,0,1))


var2=np.matrix([[1,2],[3,4]])
print(var2)
print()
print(np.swapaxes(var2,0,1))


var3=np.matrix([[1,2],[3,4]])
print(var3)
print()
print(np.linalg.inv(var3))

var4=np.matrix([[1,2],[3,4]])
print(var4)
print()
print(np.linalg.matrix_power(var4,0))#identity matrix
print(np.linalg.matrix_power(var4,-2))#inverse matrx\ix
print(np.linalg.matrix_power(var4,2))#power of matrix


# /determinate
var5=np.matrix([[1,2],[3,4]])
print(var5)
print()
print(np.linalg.det(var5))