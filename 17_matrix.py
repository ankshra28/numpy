import numpy as np
var=np.matrix([[1,2,3],[5,6,7]])
print(var)
print(type(var))

# addition and substraction is same as the array but the multiplication is not same i matrix there is dot function 

var1=np.matrix([[1,2,3],[1,2,3]])
var2=np.matrix([[1,2],[3,1],[2,3]])
# print(var1*var2)
print(var1.dot(var2))
