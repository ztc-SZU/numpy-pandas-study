"""
题目 7: 统计函数应用
某公司 6 个月的销售额 (万元) 为 [120, 135, 110, 125, 130, 140]。
- 计算销售额的总和、均值和方差。
- 找出销售额最高的月份和最低的月份。
"""
import numpy as np
arr=np.array([120, 135, 110, 125, 130, 140])
print('销售额总和:',np.sum(arr))
print('销售额的均值:',np.mean(arr))
print('销售额最高的月份:',np.argmax(arr)+1)
print('销售额最低的月份:',np.argmin(arr)+1)
