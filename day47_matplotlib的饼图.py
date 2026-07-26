# 绘制饼图
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams['font.family']='SimHei'

# 创建图表,绘制大小
plt.figure(figsize=(10,5))

# 要绘图的数据
things=['学习','娱乐','运动','睡觉','其他']
times=[6,4,1,8,5]
colors=['#66b3ff','#99ff99','#ffcc99','#ff9999','#ff4499']
explode=[0.1,0,0,0,0]

# 绘制饼图
plt.pie(times,labels=things,autopct="%1.1f%%",colors=colors,explode=explode)

# 添加标题
plt.title('一天时间的分布',color='red',fontsize=20)

# 自动优化排版
plt.tight_layout()

# 显示图表
plt.show()