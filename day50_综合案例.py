# 温度分析
# 1.导入库
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams['font.family']='SimHei'

# 2.导入数据
df=pd.read_csv('data/weather .csv')
print(df.head())

# 3.绘制气温的趋势变化图
df['date']=pd.to_datetime(df['date'])
df=df[df['date'].dt.year==2015]
plt.figure(figsize=(10,10))
plt.plot(df['date'],df['temp_max'],label='最高气温')
plt.plot(df['date'],df['temp_min'],label='最低气温')
plt.title('最高气温趋势变化图')
plt.xlabel('日期')
plt.ylabel('气温')
plt.legend()
plt.show()

# 4.绘制直方图
plt.hist(df['precipitation'],bins=5)
plt.show()