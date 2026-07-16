import numpy as np
# 计算平方根
print(np.sqrt(9))
print(np.sqrt([1,4,9]))
arr=np.array([1,25,81])
print(np.sqrt(arr))

# 计算指数
print(np.exp(1))

# 计算对数
print(np.log(2.71))

# 计算正弦值，余弦值
print(np.sin(1))
print(np.cos(np.pi))

# 计算绝对值
arr=np.array([-1,2,-3,4])
print(np.abs(arr))

# 计算a的b次幂
print(np.power(arr,2))

# 四舍五入
print(np.round([1.1,5.4,2.5,3.6]))

# 向上取整，向下取整
arr=np.array([1.1,5.4,2.5,3.6])
print(np.ceil(arr))
print(np.floor(arr))

#检查缺失值NaN
result=np.isnan([1,2,np.nan,4])
print(result)