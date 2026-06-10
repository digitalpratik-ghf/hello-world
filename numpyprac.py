import numpy as np 
a = np.array([1,2,3,4,5])
for i in a[:]:
    if i%2==0:
        print(i)