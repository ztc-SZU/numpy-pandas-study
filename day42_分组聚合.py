import pandas as pd
df=pd.read_csv('data/employees .csv')
print(df['department_id'].isna().sum())
df=df.dropna(subset=['department_id'])
print(df['department_id'].isna().sum())
df['department_id']=df['department_id'].astype('int64')
# 计算不同部门的平均薪资
df.groupby('department_id').groups # 查看分组
df.groupby('department_id').get_group # 查看具体的某个分组数据
print(df.groupby('department_id')[['salary']].mean())

# 计算不同部门不同岗位的平均薪资
df=df.groupby(['department_id','job_id'])[['salary']].mean()
df2=df.reset_index()
df2['salary']=df2['salary'].round(1)
print(df2.sort_values('salary',ascending=False))