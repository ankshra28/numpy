# Rand
# (use to create random value between 0 and 1 )
import numpy as np
var=np.random.rand(3,5)
print(var)

# randn()
# (create random value closse to zero may be positive or negative)
var1=np.random.randn(3)
print(var1)

var2=np.random.randn(4,5)
print(var2)

# ranf()
# (0 to 1 but not include 1)

var3=np.random.ranf(5)
print(var3)


# randint()
# use to generate number btw any two number

var4=np.random.randint(2,9,5)
print(var4)