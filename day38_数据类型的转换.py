import pandas as pd
data = {
    "name": ['alice', 'alice', 'bob', 'alice', 'jack', 'bob'],
    "age": [26,25,30,25,35,30],
    'city': ['NY','NY','LA','NY','SF','LA']
}
df = pd.DataFrame(data)
print(df)
print(df.duplicated())
print(df.drop_duplicates())
print(df.drop_duplicates(subset=['name']))  # 按照指定的列去重
print(df.drop_duplicates(subset=['name'],keep='last')) # 按照最新的保存

# 数据类型的转换
df=pd.read_csv('data/sleep.csv')
print(df.dtypes)
df['age']=df['age'].astype('int16')
print(df.dtypes)
df['is_male']=df['gender'].map({'Female':True,'Male':False})
print(df.is_male)