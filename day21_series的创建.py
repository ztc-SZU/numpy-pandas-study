#series的创建
import pandas as pd
s=pd.Series([10,2,3,4,5])
# 自定义索引
s=pd.Series([10,2,3,4,5],index=['A','B','C','D','E'])
print(s)

# 定义name
s=pd.Series([10,2,3,4,5],index=['A','B','C','D','E'],name='月份')
print(s)
# 通过字典来创建
s=pd.Series({"a":1,"b":2,"c":3,"d":4,"e":5})
print(s)
s1=pd.Series(s,index=["a","c"])
print(s1)