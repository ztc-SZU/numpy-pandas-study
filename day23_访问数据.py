import pandas as pd
s=pd.Series([1,2,3,4,5,6],index=['a','b','c','d','e','f'])
# 访问数据
print(s['c'])
print(s)
print(s[s<3])
print(s.head()) # 前5个
print(s.tail()) # 后5个