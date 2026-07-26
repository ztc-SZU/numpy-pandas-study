# 绘制散点图
import matplotlib.pyplot as plt
from matplotlib import rcParams
import random
rcParams['font.family']='SimHei'

# 创建图表,设置大小
plt.figure(figsize=(10,8))

# 要绘图的数据
x=[]
y=[]
for i in range(1000):
    tmp=random.uniform(0,10)
    x.append(tmp)
    y.append(2*tmp+random.gauss(0,2))

# 绘制散点图
plt.scatter(x,y,color='blue',alpha=0.5,s=20,label='数据')

# 绘制标题
plt.title('X与Y的关系',color='red',fontsize=20)

# 添加坐标轴的标签
plt.xlabel('X自变量',fontsize=10)
plt.ylabel('Y因变量',fontsize=10)

# 添加图例
plt.legend(loc='upper left')

# 添加网状线
plt.grid(True,alpha=0.1,color='blue',linestyle='--')

# 设置刻度字体大小
plt.xticks(rotation=0,fontsize=12)
plt.yticks(rotation=0,fontsize=12)

# 设置y轴范围
plt.ylim(0,30)

# 拟合曲线
plt.plot([0,10],[0,20],color='red',linewidth=2,linestyle='--')

# 显示图表
plt.show()