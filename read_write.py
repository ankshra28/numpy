import numpy as np
#Text Files (.txt, .csv)
data = np.loadtxt("data.txt",delimiter=',')
array=([[1,2,3],
        [4,5,6], 
        [7,8,9]
        ])
data=data**2
print(array)