import pandas as pd

def analysis_A1(df):
    """
    A1问题:哪些变量最影响房价？面积、楼层、房间数哪个影响更大？
    返回：相关系数矩阵、各特征与房价相关性排序结果
    """
    # 选择数值型特征计算皮尔逊相关系数
    corr_matrix = df[['price','area','unit','building_age']].corr()
    # 对房价影响因素排序，排除price自身
    price_corr_sort = corr_matrix['price'].sort_values(ascending=False)[1:]
    
    return corr_matrix, price_corr_sort

def analysis_A2(df):
    """
    A2问题:全国房价总体分布是怎样的？是否存在极端值？
    返回：房价描述统计结果
    """
    # 平均数、中位数、四分位数、标准差
    price_describe = df["price"].describe()
    return price_describe

def analysis_A3(df):
    """
    A3问题:南北向是否真比单一朝向贵？贵多少？
    返回：按朝向分组统计结果
    """
    group_result = df.groupby('toward').agg({
        'price': ['mean', 'median'],
        'unit': 'median',
        'building_age': 'mean'
    })
    return group_result