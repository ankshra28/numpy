import numpy as np 
#1D array
var1=np.array([1,2,3,4])
print(var1)
print(var1.ndim)
print()
for i in var1:
    print(i)



    #2D array
var2=np.array([[1,2,3,4],[9,8,7,6]])
print(var2)
print(var2.ndim)
print()

#this print the all elements in row for 
for i in var2:
 print(i)
print()

#this is iteration in iteration means the print all elemnet if the riws one by one
for k in var2:
   for l in k:
      print(l)

# 3D array
var3=np.array([[[8,6,4,3],[5,4,2,1]]])
print(var3)
print(var3.ndim)
print()
for i in var3:
   for j in i:
     for k in j:
      print(k)


      print()
# not use for loop again and agian so use function which is (nditer)

var3=np.array([[[8,6,4,3],[5,4,2,1]]])
print(var3)
print(var3.ndim)
print()
for i in np.nditer(var3,):
  print(i)


#  ant to chnage the datatype
var4=np.array([[[8,6,4,3],[5,4,2,1]]])

for i in np.nditer(var4,flags=['buffered'],op_dtypes=["S"]):
  print(i)


#  illetrate with indexing
var5=np.array([[[8,6,4,3],[5,4,2,1]]])

for i,d in np.ndenumerate(var5):
  print(i,d)