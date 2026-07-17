'''温度数据统计
给定某城市一周每天的最高温度Series,完成以下任务:
找出温度超过30度的天数
计算平均温度
将温度从高到低排序
找出温度变化最大的两天
'''
import pandas as pd
import numpy as np
temperatures=pd.Series([28,91,29,32,30,27,33],index=['周一','周二','周三','周四','周五','周六','周日'])
# 找出温度超过30度的天数
n=temperatures[temperatures>30].count()
print('温度超出30度的天数:',n)

# 计算平均温度
print('平均温度:',temperatures.mean())

# 将温度从高到低排序
temperatures.sort_values(ascending=False)

# 找出温度变化最大的两天
t3=temperatures.diff().abs()
print('温度变化最大的两天:',t3.sort_values(ascending=False).keys()[:2])