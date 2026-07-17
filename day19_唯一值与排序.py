"""题目 9: 唯一值与排序
给定数组 [2, 1, 2, 3, 1, 4, 3]。
- 找出数组中的唯一值并排序。
- 计算每个唯一值出现的次数。
"""
import numpy as np
arr=np.array([2, 1, 2, 3, 1, 4, 3])
u_arr,counts=np.unique(arr,return_counts=True)
print(u_arr)
print(counts)
