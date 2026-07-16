import numpy as np
# 算术运算
a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+b)
print(a*b)
print(a-b)
print(a/b)

c=[1,2,3]
d=[4,5,6]
print(c+d)

#矩阵运算
a=np.array([[1,2,3],[4,5,6],[7,8,9]])
b=np.array([[4,5,6],[7,8,9],[1,2,3]])
print(a+b)
print(a*b)
print(a-b)
print(a/b)
#与数运算
print(a+3)
print(a*3)
print(a-3)
print(a/3)

#广播机制
#同一纬度:相同，1
a=np.array([1,2,3])  #1*3
b=np.array([[4],[5],[6]])  #3*1
print(a+b)

#真正矩阵乘法@
a=np.array([[1,2,3],[4,5,6],[7,8,9]])
b=np.array([[4,5,6],[7,8,9],[1,2,3]])
print(a@b)