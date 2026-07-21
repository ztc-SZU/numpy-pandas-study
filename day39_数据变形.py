#数据变形
import pandas as pd
data = {
    'ID': [1, 2],
    'name':['alice','bob'],
    'Math': [90, 85],
    'English': [88, 92],
    'Science': [95, 89]
}
df = pd.DataFrame(data)
print(df)
# print(df.T)

# 宽表转换为长表
df2=pd.melt(df,id_vars=['ID','name'],var_name='科目',value_name='分数')
df2=df2.sort_values('name')
print(df2)  

# 长表转宽表
df2=pd.pivot(df2,index=['ID','name'],columns='科目',values='分数')
print(df2)

data = {
    'ID': [1, 2],
    'name':['alice smith','bob smith'],
    'Math': [90, 85],
    'English': [88, 92],
    'Science': [95, 89]
}
df = pd.DataFrame(data)
# 分列
df2=df[['first','last']]=df['name'].str.split(" ",expand=True)
print(df2)
df=pd.read_csv('data/sleep.csv')
df=df[['person_id','blood_pressure']]
df2=df[['high','low']]=df['blood_pressure'].str.split("/",expand=True)
print(df2)