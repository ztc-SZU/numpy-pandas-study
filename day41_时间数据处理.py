import pandas as pd
d=pd.Timestamp('2025-05-02 10:22')
print(d)
print(d.year)
print(d.month)
print(d.day)
print(d.hour,d.minute,d.second)
# 季度
print(d.quarter)
# 是否是月底
print(d.is_month_end)

# 方法
# 星期几
print(d.day_name())
# 转换为天
print(d.to_period('D'))
# 转换为季度
print(d.to_period('Q'))
# 转换为月度
print(d.to_period('M'))
# 转换为年度
print(d.to_period('Y'))
# 转换为周维度
print(d.to_period('W'))

# 字符串转换为日期类型
a=pd.to_datetime('20250502')
print(a)

# dataframe类型转换
df=pd.DataFrame(
    {
        'sales':[100,50,60],
        'date':['20250202','20250708','20021003']
    }
)
df['datetime']=pd.to_datetime(df['date'])
df['week']=df['datetime'].dt.day_name()
print(df)

# csv日期转换
df=pd.read_csv('data/weather .csv',parse_dates=['date'])
print(df['date'].dt.day_name())

# 日期数据作为索引
df.set_index('date',inplace=True)
print(df.loc['2013-01':'2013-02'])

# 时间间隔
d1=pd.Timestamp('2023-01-15')
d2=pd.Timestamp('2023-02-05')
print(d2-d1)

days=pd.date_range("2025-07-03","2026-02-09",freq="W")
print(days)
days=pd.date_range("2025-07-03",periods=10,freq="W")
print(days)

# 重新采样
df.set_index('date',inplace=True)
print(df[["temp_max","temp_min"]].resample("YS").mean())

print(df[["temp_max","temp_min"]].resample("YS").mean())