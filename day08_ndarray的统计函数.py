import numpy as np
# 求和
print(np.sum([1,2,3]))

# 求平均值
print(np.mean([1,2,3]))

# 求中位数
print(np.median([1,2,3]))
print(np.median([1,2,3,4]))

# 求方差，标准差
print(np.var([1,2,3]))
print(np.std([1,2,3]))

# 计算最大值，最小值
arr=np.random.randint(1,20,8)
print(arr)
print(np.max(arr),np.argmax(arr))
print(np.min(arr),np.argmin(arr))

 # 计算分位数
print(np.percentile(arr,20))

# 累积和，累积积
arr=np.array([1,2,3])
print(np.sum(arr))
print(np.cumsum(arr))
print(np.cumprod(arr))