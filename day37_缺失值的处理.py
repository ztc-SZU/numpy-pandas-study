# 缺失值的处理
import pandas as pd
import numpy as np
s=pd.Series([1,2,np.nan,None,pd.NA])
print(s)
df=pd.DataFrame([[1,pd.NA,2],[2,3,5],[None,4,6]],columns=['第一列','第二列','第三列'])
# 检查是否有缺失值
print(s.isna())
print(s.isnull())
print(df.isna())
print(df.isnull())

# 检查缺失值的个数
print(s.isna().sum())
print(df.isna().sum())  # 按列
print(df.isna().sum(axis=1))  # 按行

# 剔除缺失值
print(s.dropna())
print(df.dropna()) # 剔除一整条数据
print(df.dropna(how="all")) # 如果所有值都是缺失值，剔除这一行
print(df.dropna(thresh=3)) # 如果至少有n个不是缺失值，就保留
print(df.dropna(axis=1)) # 剔除一整列的数据
print(df.dropna(subset=['第一列']))

# 填充缺失值
df=pd.read_csv('data/weather_withna .csv')
df.tail()

# 使用字典来填充
print(df.fillna({'temp_max':20}).tail())