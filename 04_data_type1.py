#how to find the data type
import numpy as np
var=np.array([1,2,3,4])
print("data type:",(var.dtype))
print(var.dtype)

#convert data type from one to another
var1=np.array([4,5,6,7,8],dtype=np.int8)
print("data type:",var1.dtype)


#convert one data type to another
x=np.array([1,2,3,4],dtype="U")
print(x.dtype)
print(x)



#use datatye as a function
x2=np.array([1,2,3,4,5])
new=np.float32(x2)# this convert the dtype of x2 in the flaot
print(x2.dtype)
print(x2)# this print the dtype of x2 which is int
print(new)
print(new.dtype)#this print the dtype of new which is float


x3=np.array([1,2,3,4,5])
new=np.float32(x2)# this convert the dtype of x2 in the flaot
print(x3.dtype)
print(x3)# this print the dtype of x2 which is int
print(new)
print(new.dtype)


#again convert the float into the integer
new_one=np.int_(new)
print(new_one.dtype)
print(new_one)


# directly convert
x3=np.array([1,2,3,4])
new1=x3.astype(float)
print(x3)
print(new1)