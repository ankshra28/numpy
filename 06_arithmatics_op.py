import numpy as np

#here arithmatics operation perform as a function
b2D=np.array([[1,2,3,4],[5,6,7,8]])
a2D=np.array([[1,2,3,4],[5,6,7,8]])
varadd=np.multiply(b2D,b2D) #here call the function
print(b2D)
print()
print(a2D)
print()
print(varadd)

#add any constant number
x=np.array([1,2,3,4])
xadd=x+3
print(xadd)

#as like addition we can perform substarction, multiplications addition and modulation


# modulation 
var=np.array([1,2,3,4])
var1=var%3
print(var1)


# reciprocol
# var2=np.array([1,2,3,4])
# var2=var.reciprocal
# print(var2)
print()
var2=np.reciprocal([1,2,3,4])
print(var2)



# power
n=np.array([1,2,3])
m=np.array([2,3,4])
c=np.power(n,m)
print(c)


#2d array
a=np.array([[1,2,3,4],
            [2,3,4,5]])
b=np.array([[1,2,3,4],
            [2,3,4,5]])

d=np.add(a,b)
print(d)

print()
e=a*b
print(e)