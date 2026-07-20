import numpy as np
import pandas as pd
# 通过series创建
s1=pd.Series([1,2,3,4,5])
s2=pd.Series([5,4,2,8,3])
df=pd.DataFrame({"第1列":s1,"第2列":s2})
print(df)

# 通过字典来创建
df1=pd.DataFrame(
    {
        "id":[1,2,3,4,5],
        "name":["A","b",'c','d','e'],
        "age":[5,8,6,73,4]
    }
)

# 行索引:
print(df1.index)

# 列标签:
print(df1.columns)

# 值
print(df1.values)

# 维度
print(df1.ndim)

# 形状
print(df1.shape)

# 元素个数
print(df1.size)

# 数据类型
print(df1.dtypes)

# 行列转置
print(df1.T)

# 获取某行元素
print(df1.loc[4])
print(df1.iloc[3])
# 获取某列的元素
print(df1.loc[:,"name"])
print(df1.iloc[:,0])

# 单个元素
print(df1.at[3,'name'])
print(df1.iat[2,1])
print(df1.loc[3,'name'])
print(df1.iloc[2,1])