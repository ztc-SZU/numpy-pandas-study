"""
2: 学生成绩统计
某班级 5 名学生的数学成绩。
- 计算成绩的平均分、中位数和标准差。
- 将成绩转换为百分制(假设满分为 100)。
"""
import numpy as np
score=np.array([82,85,74,68])
print(score)
print(np.sort(score))
print('平均分:',np.mean(score))
print('中位数:',np.median(score))
print('标准差:%.3f'%np.std(score))
print(score/10)