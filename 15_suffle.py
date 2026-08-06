import numpy as np
var=np.array([1,2,3,4,5])
np.random.shuffle(var)
print(var)

# UNIQUE)
var1=np.array([1,2,3,4,2,6,3,8,3])
# print the uniue number not repetaed
x=np.unique(var1)
print(x)
x1=np.unique(var1,return_index=True,return_counts=True)
print(x1)

print()
# Resize function
var2=np.array([1,2,3,4,5,6])
y=np.resize(var2,(2,3))
print(y)

# 2 is number of rows and 3 is number of column


# Flatten(convert 2d to 1d with the orders C,F,A,K) by defualt C order is 

var2=np.array([1,2,3,4,5,6])
y=np.resize(var2,(2,3))
print(y)
print()
print(y.flatten())
print()
print(y.flatten(order="C"))
print()

print(y.flatten(order="F"))
print()

print(y.flatten(order="K"))
