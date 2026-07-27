import sys
import io
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")
# 1.导入库
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import rcParams
import os
rcParams['font.sans-serif']=['SimHei']

def data_clean_pipeline():
    """
    数据清洗完整流水线：导入数据,概览,清洗,类型转换,特征构造
    return: df_clean 清洗完成的数据集
    """
    # 2.导入数据
    df=pd.read_csv('project01_房地产市场分析/data/house_sales .csv')

    # 3.数据概览
    print('总记录数:',len(df))
    print('字段数量:',len(df.columns))

    # 4.数据清洗
    # 删除无用的数据列
    df.drop(columns='origin_url',inplace=True)
    print(df.head())

    #检查是否有缺失值
    print(df.isna().sum())

    # 删除缺失值
    df.dropna(inplace=True)
    print(df.isna().sum())
    print(len(df))

    # 检查是否有重复值
    print(df.duplicated().sum())

    # 删除重复数据
    df.drop_duplicates(inplace=True)

    # 面积的数据类型转换
    df['area']=df['area'].str.replace('㎡','').astype('float')

    # 售价的数据类型转换
    df['price']=df['price'].str.replace('万','').astype('float')

    # 朝向的数据类型转换
    df['toward']=df['toward'].astype('category')

    # 单价的数据类型转换
    df['unit']=df['unit'].str.replace('元/㎡','').astype('float')

    # 建造年份的数据类型转换
    df['year']=df['year'].str.replace('年建','').astype('int')

    # 异常值的处理
    # 房屋面积的异常处理
    df=df[(df['area']<600)&(df['area']>20)]

    # 房屋售价的异常处理  IQR
    Q1=df['price'].quantile(0.25)
    Q3=df['price'].quantile(0.75)
    IQR=Q3-Q1
    low_price=Q1-1.5*IQR
    high_price=Q3+1.5*IQR
    df=df[(df['price']>low_price)&(df['price']<high_price)]

    # 5.新数据特征构造
    # 地区 district
    df['district']=df['address'].str.split('-').str[0]

    # 楼层的类型 floor_type
    df['floor_type']=df['floor'].str.split('（').str[0].astype('category')
    print(df['floor_type'])

    # 是否是直辖市 zxs
    def fun2(str2):
        if str2 in ['北京','上海','天津','重庆']:
            return 1
        else:
            return 0
    df['zxs']=df['city'].apply(lambda x: fun2(x))

    # 卧室的数量bedrooms
    df['bedrooms']=df['rooms'].str.split('室').str[0].astype('int')

    # 客厅的数量livingrooms
    df['livingrooms']=df['rooms'].str.extract(r'(\d+)厅').astype('int')

    # 年龄 building_age
    df['building_age']=2025-df['year']

    # 价格的分段 price_labels
    df['price_labels']=pd.cut(df['price'],bins=4,labels=['低价','中价','高价','奢华'])

    # 返回清洗完成的数据
    df_clean=df
    return df_clean


if __name__ == "__main__":
    df_clean = data_clean_pipeline()

    # 在这里保存清洗后csv的代码
    os.makedirs("data/processed", exist_ok=True)
    df_clean.to_csv("data/processed/clean_data.csv", index=False, encoding="utf-8-sig")
    print("✅ 数据清洗完成，文件已保存")