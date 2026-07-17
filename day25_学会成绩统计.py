'''创建一个包含10名学生数学成绩的Series,成绩范围在50-100之间。
计算平均分、最高分、最低分，并找出高于平均分的学生人数。'''
import pandas as pd
import numpy as np
np.random.seed(42)
values=np.random.randint(50,101,10)
indexes=[]
for i in range(1,11):
    indexes.append('学生'+str(i))
scores=pd.Series(values,indexes)
print('平均分:',scores.mean())
print('最低分；',scores.min())
print('最高分:',scores.max())
# 高于平均分的人数
mean=scores.mean()
print('高于平均分的人数:',len(scores[scores>mean]))
