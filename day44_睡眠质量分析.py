# 1.导入库
import pandas as pd
import numpy as np
# 2.导入数据
df=pd.read_csv('data/sleep.csv')
print(df.info())

# 3.数据清洗
print(df.isna().sum())
df.drop(columns='sleep_disorder',inplace=True)

# 4.数据特征的构造
df['gender']=df['gender'].astype('category')
df['occupation']=df['occupation'].astype('category')
df['bmi_category']=df['bmi_category'].astype('category')
print(df.head())
df[['high','low']]=df['blood_pressure'].str.split('/',expand=True)
print(df)

# 睡眠质量分箱
labels=['差','中','优']
df['quality_level']=pd.cut(df['sleep_quality'],bins=3,labels=labels)
age_labels=['青少年','中年','老年']
df['age_level']=pd.cut(df['age'],bins=3,labels=age_labels)
print(df)

# 5.数据的统计分析
print(df['bmi_category'].value_counts())

# 根据不同的bmi分组
df1=df.groupby('bmi_category').agg({
    'sleep_duration':'mean',
    'sleep_quality':'mean'
})
print(df1)