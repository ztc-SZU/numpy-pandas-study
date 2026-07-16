import numpy as np
# 排序
np.random.seed(0)
arr=np.random.randint(1,100,20)
print(arr)
# arr.sort()
print(np.sort(arr))
print(np.argsort(arr))

# 去重
print(np.unique(arr))

# 拼接
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])
print(np.concatenate((arr1,arr2)))

# 分割
print(np.split(arr,4))
print(np.split(arr,[6,12,18]))

# 调整数组成形状
print(np.reshape(arr,[4,5]))
