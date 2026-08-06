import numpy as np
var=np.array([1,2,3,4])
var1=np.array([5,6,7,8])
ar =np.concatenate((var,var1))
print(ar)


# 2D array
a=np.array([[1,2],[3,4]])
b=np.array([[4,5],[6,7]])
c=np.concatenate((a,b),axis=1)
print(c)


# add my using stack function
var2=np.array([1,2,3,4])
var3=np.array([5,6,7,8])
ar1 =np.stack((var2,var3),axis=1)

print(ar1)
print()
ar2=np.vstack((var1,var2)) 
# along row
print(ar2)

print()
ar3=np.hstack((var1,var2))
# along column 
print(ar3)

print()
ar4=np.dstack((var1,var2))
# along height
print(ar4)



# SPLIT Array
print()
# 1D array
s= np.array([1,2,3,4,5,6])
print(var)
print()
r=np.array_split(s,4)
print()
print(r)
print()
print(r[0])

print() 
# 2D array
s1= np.array([[1,2,3],[4,5,6]])

n=np.array_split(s1,3)
print(n)
 