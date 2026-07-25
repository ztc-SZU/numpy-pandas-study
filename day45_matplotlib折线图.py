# 绘制折线图
import matplotlib.pyplot as plt
from matplotlib import rcParams  #字体
rcParams['font.family']='SimHei'
# 创建图表,设置大小
plt.figure(figsize=(10,5))

# 要绘图的数据
month=['一月','二月','三月','四月']
sales=[100,150,80,130]

# 绘制折线图
plt.plot(month,sales,label='产品A',color='orange')

# 添加标题
plt.title('2025年度销售趋势',color="red",fontsize=20)

# 添加坐标轴信息
plt.xlabel('月份',fontsize=10)
plt.ylabel('销售额(万元)',fontsize=10)

# 添加图例
plt.legend(loc='upper left')

# 添加网状线
plt.grid(True,alpha=0.1,color='blue',linestyle='--')

# 设置刻度字体大小
plt.xticks(rotation=60,fontsize=10)

# 设置y轴范围
plt.ylim(0,160)

# 每个数据点显示数值
for x,y in zip(month,sales):
    plt.text(x,y,str(y),ha='center',va='bottom',fontsize='10')
# 显示图表
plt.show()