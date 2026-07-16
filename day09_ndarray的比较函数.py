import numpy as np
# 是否大于
print(np.greater([3,4,5,6,7],4))

# 是否小于
print(np.less([3,4,5,6,7],4))

# 是否等于
print(np.equal([3,4,5,6,7],4))
print(np.equal([3,4,5],[1,4,7]))

# 逻辑与或非
print(np.logical_and([1,0],[1,1]))
print(np.logical_or([1,0],[1,1]))
print(np.logical_not([1,0,1]))

# 检查元素至少有一个为true
print(np.any([0,1,0,1]))

# 检查是否全部元素为True
print(np.all([1,1,1,1]))

# 自定义条件
# print(np.where(条件。符合条件，不符合条件))
arr=np.array([1,2,3,4,5])
print(np.where(arr>3,arr,0))

score=np.random.randint(50,100,20)
print(score)
print(np.where(score<60,'不及格',np.where(score<80,'良好','优秀')))

# np.select(条件，返回的结果)
print(np.select([score>80,(score<=80)&(score>60),score<=60],['优秀','良好','及格'],default='未知'))