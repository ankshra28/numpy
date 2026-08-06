import numpy as np
var=np.array([1,2,3,4,5,8,7])
print(var)
print()
print(var.shape)
print()
print(var.ndim)
print()
# slicing
print("start to 8:",var[:6])

print()
print("2 to end:",var[1:])

print()
print("2 to 5:",var[1:5])

print()
print("start to end:",var[::])


# jumping

print()
print("jump by step 2",var[1:6:2])



# 2D
var1=np.array([[1,2,3,4,5],[6,7,8,9,10],[11,12,13,14,15]])
print(var1)
print()
print("6 to 9",var1[1,0:4])
# var1[inedx of row,inde of element starting:index of end ememnt]


print()
var2=np.array([
  [
 [ 1,2,3,4,5],[6,7,8,9,10]
  ],
  [
    [11,12,13,14,15],
[13,14,18,19,90]
]
])
print(var2)
print(var2.shape)
print(var2.ndim)