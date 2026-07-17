import pandas as pd
import numpy as np
# 常用函数
s=pd.Series([10,2,np.nan,None,3,4,5],index=['A','B','C','D','E','F','G'])
print(s)
print(s.head()) # 获取前五行
print(s.tail()) # 获取后五行
# 查看所有描述的信息
print(s.describe())
# 获取元素个数
print(s.count())
# 获取元素索引
print(s.keys()) #方法
print(s.index) # 属性

# 检查Series中每一个值是否为缺失值
print(s.isna())

# 检查是否含有某个数值
print(s.isin([4,5]))

print(s.mean()) # 求平均值
print(s.sum()) # 求总和
print(s.min()) # 求最小值
print(s.max()) # 求最大值
print(s.var()) # 求方差
print(s.std()) # 求标准差
print(s.median()) # 求中位数

# 求分位数
print(s.quantile(0.8))

# 求众数
s['H']=4
print(s.mode())

# 求每个值的数量
print(s.value_counts())

# 去重
print(s.drop_duplicates())
print(s.nunique()) # 去重后元素的个数

# 排序值，索引
s.sort_index() # 按索引排序
s.sort_values() # 按值排序