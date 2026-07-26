# 绘制柱状图
import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams['font.family']='SimHei'

# 创建图表,设置大小
plt.figure(figsize=(10,5))

# 要绘图的数据
subjects=['语文','数学','英语','科学']
scores=[85,92,78,88]

# 绘制柱状图
plt.bar(subjects,scores,label='小红',color='orange',width=0.4)

# 添加标题
plt.title('2025成绩分布',color='red',fontsize=20)

# 添加坐标轴标签
plt.xlabel('科目',fontsize=10)
plt.ylabel('分数',fontsize=10)

# 添加图例
plt.legend(loc='upper right')

# 添加网状线
plt.grid(axis='y',alpha=0.1,color='blue',linestyle='--')

# 设置刻度字体大小
plt.xticks(rotation=0,fontsize=12)
plt.yticks(rotation=0,fontsize=12)

# 设置y轴范围
plt.ylim(0,100)

# 在每个点上显示数据值
for x,y in zip(subjects,scores):
    plt.text(x,y,str(y),ha='center',va='bottom',fontsize=10)

# 自动优化排版
plt.tight_layout()

# 显示图表
plt.show()