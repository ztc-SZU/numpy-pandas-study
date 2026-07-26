import matplotlib.pyplot as plt
from matplotlib import rcParams
rcParams['font.family']='SimHei'
# 模拟 3 门课的成绩
data = {
    '语文': [82, 85, 88, 70, 90, 76, 84, 83, 95],
    '数学': [75, 80, 79, 93, 88, 82, 87, 89, 92],
    '英语': [71, 72, 68, 65, 78, 80, 85, 90, 95]
}
plt.figure(figsize=(8,6))
plt.boxplot(data.values(),tick_labels=data.keys())
plt.title('各类成绩分布箱线图')
plt.ylabel('分数')
plt.grid(axis='y',alpha=0.5,linestyle='--')
plt.show()