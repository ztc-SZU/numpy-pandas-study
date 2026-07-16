"""
题目 1: 温度数据分析
某城市一周的最高气温（℃）。
- 计算平均气温、最高气温和最低气温。
- 找出气温超过 30℃ 的天数。
"""
import numpy as np
temps=np.array([28,29,30,31,32,28])
print(temps)
print('平均气温:')
print('%.3f'%np.mean(temps))
print('最高气温:')
print(np.max(temps))
print('最低气温:')
print(np.min(temps))
print('气温高于30度的天数:')
print(len(temps[temps>30]))
