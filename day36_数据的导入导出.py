# 数据的导入
import pandas as pd
df=pd.read_csv('data/employees .csv')
print(type(df))
print(df.salary.mean())

# 数据的导出
df=df.tail()
df.to_csv('data/new .csv')

# json
df=pd.read_json('data/data1 .json')
print(df)
print(type(df))

# 复杂json处理
import json
with open('data/test .json') as f:
    data=json.load(f)
df=pd.DataFrame(data['users'])
print(df)