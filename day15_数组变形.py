"""
题目 5: 数组变形
创建一个 1 到 12 的一维数组, 并转换为 (3, 4) 的二维数组。
- 计算每行的和与每列的平均值。
- 将数组展平为一维数组。
"""
import numpy as np
arr=np.arange(1,13,1)
print(arr)
arr=np.reshape(arr,(3,4))
print('每行的和:',np.sum(arr,axis=1))
print('每列的平均值:',np.mean(arr,axis=0))
arr=np.reshape(arr,(12))
print(arr)

