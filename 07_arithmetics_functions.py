import numpy as np
var=np.array([1,2,3])
#give the minimum value of the matrix
print(np.min(var))




#give position of the min value of array
print(np.argmin(var))



#give max element of matrix
print(np.max(var))


#give position of max element if the array
print(np.argmax(var))


#give square root of the elements of array
print(np.sqrt(var))


#give value of cos of element of the array
print(np.cos(var))


#give sin value of the elements od the matrix
print(np.sin(var))


#give cumsum value of matrix
print(np.cumsum(var))



#2d array
var2=np.array([[6,3,8],[9,1,5]])

#give the min elents of the column beacuse axis=0 belongs to the col
print(np.min(var2,axis=0))


#axis=1 give the values of the rows
print(np.min(var2,axis=1))