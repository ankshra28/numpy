import numpy as np
#from built in python container (list, tuples)
#using list
arr1=np.array([1,2,3,4,5])
print(arr1)

# this is also a way of create a array
a=[1,2,3,4,6]
b=np.array(a)

print(b)

#using tuples
arr2=np.array((1,2,3,4,5))
print(arr2)


# this is way to find the data type of the data
arr2=np.array((1,2,3,4,5))
print(arr2)
print(type(arr2))
# arr2.size
# arr2.shape


# help(np.array)


#create numpy array as input
a=[]
for i in range(1,4):
  int_a=int(input("enter:"))
  a.append(int_a)
print(np.array(a))  


#create n dimension array
arrn=np.array([1,2,3.4], ndmin=10)
print(arrn)
print(arrn.ndim)