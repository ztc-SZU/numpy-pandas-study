import sys
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
import numpy as np
#维度，形状，元素个数，元素类型,转置。
#创建0维ndarray数组
arr=np.array(5)
print(arr)
print('arr的维度',arr.ndim)
print('arr的形状',arr.shape)
print('arr的元素个数',arr.size)
print('arr的元素类型',arr.dtype)
print('arr的转置',arr.T)

#创建1维ndarray数组
arr=np.array([1,2,3])
print(arr)
print('arr的维度',arr.ndim)
print('arr的形状',arr.shape)
print('arr的元素个数',arr.size)
print('arr的元素类型',arr.dtype)
print('arr的转置',arr.T)

#创建2维ndarray数组
arr=np.array([[1,2,3],[4,5,6]])
print(arr)
print('arr的维度',arr.ndim)
print('arr的形状',arr.shape)
print('arr的元素个数',arr.size)
print('arr的转置',arr.T)