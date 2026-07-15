import numpy as np
#一维数组的索引与切片
arr=np.random.randint(1,100,20)
print(arr)
print(arr[10]) #访问元素
print(arr[:]) #获取全部的数据
print(arr[2:5]) #start:end+1 左包又不包
print(arr[slice(2,5)])
print(arr[(arr>10) &(arr<50)])

#二维数组的索引与切片
arr=np.random.randint(1,100,(4,8))
print(arr)
print(arr[1,3])
print(arr[1,2:5])
print(arr[2][arr[2]>50])
