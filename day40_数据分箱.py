# 数据分箱
import pandas as pd
df=pd.read_csv('data/employees .csv')
df1=df.head(10)[['employee_id','salary']]
print(df1)
pd.cut(df1['salary'],bins=2)  # bins=n,分成n段区间,起始值,结束值是所有数据的最小值,最大值
print(pd.cut(df1['salary'],bins=2).value_counts())
df2=pd.cut(df1['salary'],bins=[0,10000,20000,30000],labels=['低','中','高'])  # bins=list,分成n段区间
print(df2)
pd.qcut(df1['salary'],3)    # 均分成3份

# 睡眠数据
df=pd.read_csv('data/sleep.csv')
df1=df.head(10)[['person_id','sleep_quality']]
df['睡眠质量']=pd.cut(df['sleep_quality'],bins=3,labels=['差','中','优'])
print(df['睡眠质量'].value_counts())

# df.rename() df.set_index() df.reset_index()
df=pd.DataFrame(
    {
        "name":['a','b','c','d'],
        "age":[20,30,40,50],
        "gender":['female','male','female','male']
    }
)
df.set_index("name",inplace=True)
print(df)
df.reset_index(inplace=True) # 复原
print(df)
df.rename(columns={"age":"年龄"},index={0:4},inplace=True)
print(df)