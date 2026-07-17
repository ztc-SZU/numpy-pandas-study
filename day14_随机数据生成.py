"""
题目 4: 随机数据生成
生成一个 (3, 4) 的随机整数数组, 范围 [0, 10)。
- 计算每列的最大值和每行的最小值。
- 将数组中的所有奇数替换为 -1。
"""
import numpy as np
np.random.seed(0)
arr=np.random.randint(0,10,(3,4))
print(arr)
print('每列最大值:',np.max(arr,axis=0))
print('每行最小值:',np.min(arr,axis=1))
print(np.where(arr%2==1,-1,arr))