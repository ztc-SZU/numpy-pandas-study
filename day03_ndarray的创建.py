import sys
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
#基础的创建方法
import numpy as np
list=[1,2,3]
arr=np.array(list)
print(arr)
print(arr.ndim)

#copy
arr1=np.copy(arr)
print(arr1)
arr1[0]=3
print(arr1)
print(arr)
print(arr1.ndim)

#预定义形状
#全0
arr=np.zeros((2,3))
print(arr)
arr=np.zeros((2,3),dtype=int)
print(arr)
#全1
arr=np.ones((3,))
print(arr)

#未初始化
#empty
arr=np.empty((2,))
print(arr)

#full
arr=np.full((3,),2025)
print(arr)

#--like是形状相同
arr1=np.zeros_like(arr)
print(arr1)

#等差数列 (2,4,6,8) arange(first,end,步长),不包含end[)
arr=np.arange(2,10,2)
print(arr)

#等间隔数列
arr=np.linspace(0,10,3)
print(arr)

#对数间隔 logspace(first,end,number,base)
arr=np.logspace(0,4,3,base=2)
print(arr)

#特殊矩阵
#单位矩阵(主对角线为1，其余为0)
arr=np.eye(3)
print(arr)

#对角矩阵
arr=np.diag([1,2,3])
print(arr)

#随机数组生成
#生成0到1之间随机浮点数(均匀分布)
arr=np.random.rand(2,3)
print(arr)

#指定区间
arr=np.random.uniform(1,3,(2,3))
print(arr)

#指定区间随机整数
arr=np.random.randint(1,3,(2,3))
print(arr)

#生成随机数列(正态分布)
arr=np.random.randn(2,3)
print(arr)

#设置随机种子
np.random.seed(20)
arr=np.random.randint(1,3,(2,3))
print(arr)
