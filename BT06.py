import numpy as np

a = np.array([1, 2, 3, 4]).reshape(4, 1)   
b = np.array([10, 20, 30, 40, 50]).reshape(1, 5) 

c = np.sqrt(a * b) 
print(c)
print("Shape:", c.shape)
