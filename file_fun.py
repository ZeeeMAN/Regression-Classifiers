import numpy as np
from numpy.conftest import dtype

arr1 = np.array([1, 2, 3])
arr2 = np.asarray((1, 2, 4))
arr3 = np.arange(10, 3, 5)
arr4 = np.linspace(0, 4, 6)
arr5 = np.zeros((0, 2, 3))
arr6 = np.ones((1, 2), dtype=int)
arr7 = np.empty((2, 2))
arr8 = np.full((1, 2), 3)
arr9 = np.eye(2)
arr10 = np.identity(3)

print(arr1)
print(arr2)
print(arr3)
print(arr4)
print(arr5)
print(arr6,dtype())
print(arr7)
print(arr8)
print(arr9)
print(arr10)