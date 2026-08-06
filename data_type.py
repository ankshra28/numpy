import numpy as np
#DATA TYPE WE CAN CONVERT THE DATA TYPE ACCORDING TO U 
arr=np.array([1,2,3], dtype=np.float32)
print(arr)

#make the float as the int with size 32
arr1=np.array([1.9,2.8,3.4],dtype=np.int32)
print(arr1)   

boolean=np.array([True,False,True],dtype=np.int32) 
print(boolean)


dtype=[('name','U10'),('age','i4'),('height','f4')]
arr=np.array([
    ('Ayushi',35,5.6),
     ('Bob', 30, 6.0)
],dtype=dtype)
print(arr)

#U10 is unicode with max length 10
#i4 means the size of integer is 4 byte = 32 bites
#f4 means the size of integer is 4 bytes =32 bites

#Access a column 
print(arr['age'])



#Access a row
print(arr[0])
print(arr[1])

#Access the particular value
print(arr['name'][0])
print(arr['age'][1])  