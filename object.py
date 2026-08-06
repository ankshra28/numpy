import numpy as np

#this is normal aaray list so it convert all the dataypes into the string with unicode 
het=np.array([1,'h',8.9,True])
print(het)
#output ['1','h','8.9','True']


#convert the arrsy list into the object
het=np.array([1,'h',8.9,True],dtype=object)
print(het)
#output [1,'h',8.9,True]
print(het.dtype)
print(type(het[0])) 