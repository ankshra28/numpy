import numpy as np
var=np.array([1,2,3,2,4,5,6,7,2])

x=np.where(var==2)
print(x)
# it give the index number where is 2 is present 


# Search sorted array use to inster the element in the sorted array 

# this give the position or index of array where the elemnet can be stored in the list (left to right)
print()
var1=np.array([1,2,3,4,6,7,8,9,10,11])
 
x1=np.searchsorted(var1,5)
print(x1)

print()
# (right to left )
x2=np.searchsorted(var1,5, side="right")
print(x2)

print()
# Sort array

var3=np.array([4,3,6,8,2,6,9,10])


print(np.sort(var3))

var4=np.array([[4,3,6],[8,2,6],[9,10,11]])
print(np.sort(var4))

# Filter Array (use to get particular elmenent)
# jo vaue chahiye uske liye true jo nhi chahiye uske liye False
print()
var_1=np.array(["a","f","g","b"])
f=[True,False,False,False]
new=var_1[f]
print(new)
