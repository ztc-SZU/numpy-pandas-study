"""
题目 6: 布尔索引
生成一个 (5, 5) 的随机数组, 范围 [0, 20)。
- 找出数组中大于 10 的元素。
- 将所有大于 10 的元素替换为 0。
"""
import numpy as np
np.random.seed(0)
arr=np.random.randint(0,20,(5,5))
print(arr)
print(arr[arr>10])
arr[arr>10]=0
print(arr)
