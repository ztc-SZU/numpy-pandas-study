import numpy as np
import pandas as pd
# 通过series创建
s1=pd.Series([1,2,3,4,5])
s2=pd.Series([5,4,2,8,3])
df=pd.DataFrame({"第1列":s1,"第2列":s2})
print(df)

# 通过字典来创建
df=pd.DataFrame(
    {
        "id":[1,2,3,4,5],
        "name":["A","b",'c','d','e'],
        "age":[5,8,6,73,4]
    }
)