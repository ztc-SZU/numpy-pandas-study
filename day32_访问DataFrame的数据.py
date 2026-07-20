import numpy as np
import pandas as pd

# 通过字典来创建
df=pd.DataFrame(
    {
        "id":[1,2,3,4,5],
        "name":["A","b",'c','d','e'],
        "age":[5,8,6,73,4]
    }
)

# 获取单列数据
print(df['name'])
print(df.name)
print(df[['name']])

# 获取多列数据
print(df[['name','age']])

# 获取部分数据
print(df.head(3))
print(df.tail(3))

# 随机抽样
print(df.sample(3))

# 使用布尔索引筛选数据
print(df[df.age>10])