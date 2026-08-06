import numpy as np
 #copy means form a new copy an array which is stored in new memory 
var=np.array([1,2,3,4])
co=var.copy()
print("copy:",co)

# if we want to add some extra data then it  does not add in this existing array 
var[0]=40  #0 is index value where u want to add the number
print(var)
#[40 2  3  4] output
print("copy:",co)
#[ 2  3  4] output


  # VIEW

var2=np.array([2,4,5,6])
vi=var2.view()

var2[2]=98
print("view:",vi)