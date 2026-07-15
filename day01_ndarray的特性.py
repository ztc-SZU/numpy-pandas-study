# ndarray
##1.ndarray特性
### 多维性
import numpy as np
arr = np.array(5) #创建0维ndarray数组
print('arr的维度', arr.ndim)

arr=np.array([1, 2, 3, 4]) #创建1维ndarray数组
print('arr的维度', arr.ndim)

arr=np.array([[1,2,3],[4,5,6]])
print('arr的维度',arr.ndim)

###同质性
arr=np.array([1,"hello"])
print(arr)

arr=np.array([1,2.5])
print(arr)