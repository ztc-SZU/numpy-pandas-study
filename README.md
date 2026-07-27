# numpy-pandas-study
深圳大学 计算机科学与技术卓越班 | 大二开学前暑假AI前置自学仓库
## 仓库简介
本仓库用于记录Numpy、Pandas数据分析全套练习代码+ 独立实战数据分析项目，为后续大模型数据预处理打下数学基础，每日更新当日学习练习，完整记录自学过程，用于保研实验室面试履历展示。

## 当前目录文件说明
- day01_ndarray的特性.py：ndarray多维数组基础，0维/1维/2维数组定义、`.ndim`维度属性
- day02_ndarray的属性.py：数组shape形状、size元素总数、dtype数据类型等基础属性
- day03_ndarray的创建.py：多种数组创建方式，arange、ones、zeros、随机数组生成
- day04_ndarray的数据类型.py：int/float/布尔类型转换、自定义数组dtype
- day05_ndarray的索引与切片.py：一维、二维数组取值、区间切片、步长截取
- day06_ndarray的运算.py：数组基础四则运算、广播机制基础
- day07_ndarray基本数学函数.py：内置数学计算函数，三角函数、对数、幂运算等
- day08_ndarray的统计函数.py：最值、均值、求和、方差、标准差等统计运算
- day09_ndarray的比较函数.py：数组元素大小比较、布尔掩码筛选数据
- day10_ndarray的排序.py：数组sort排序、索引排序、升序降序控制
- day11_温度数据分析.py：numpy综合实战，温度数据清洗、统计分析案例
- day12_学生成绩统计.py：二维成绩数组，均值、极值、排名综合统计实战
- day13_矩阵运算.py：矩阵乘法、矩阵转置、矩阵拼接与分割操作
- day14_随机数据生成.py：各类随机数组、正态分布、均匀分布随机数据创建
- day15_数组变形.py：reshape重塑维度、flatten展平、数组转置操作
- day16_布尔索引.py：布尔掩码批量筛选、多条件复合筛选数组元素
- day17_统计函数应用.py：高阶统计运算、分位数、协方差、相关系数计算
- day18_数组拼接.py：hstack/vstack/concatenate数组横向、纵向合并分割
- day19_唯一值与排序.py：unique去重、argsort索引排序、多维度排序控制
- day20_综合应用.py：Numpy综合实战，多维度数据集批量处理
- day21_series的创建.py：Pandas Series一维序列创建、列表/数组生成序列
- day22_series的属性.py：Series索引、值、dtype、size、shape基础属性查看
- day23_访问数据.py：Series位置索引、标签索引、切片取值、条件筛选
- day24_常用方法.py：Series缺失值处理、均值、最值、计数、字符串处理方法
- day25_学生成绩统计.py：Pandas Series学生成绩统计、排名、均值极值实战
- day26_温度数据分析.py：Series温度时序数据清洗、趋势统计分析
- day27_股票价格分析.py：股票时序Series数据，涨跌均值、波动统计实战
- day28_销售数据分析.py：单日销售序列数据、销量统计、极值筛选案例
- day29_每小时销售数据.py：小时级时序销售数据、周期波动、分段统计实战
- day30_dataframe的创建.py: Pandas DataFrame二维表格创建，字典/数组/列表生成数据表
- day31_dataframe的属性.py: DataFrame行列索引、dtype、shape、info基础属性查看
- day32_访问dataframe的数据.py: DataFrame列、行、单元格取值，条件筛选、切片操作
- day33_学生成绩分析.py: DataFrame完整实战，多维度学生成绩统计、排名、分组计算
- day34_销售数据分析.py: 销售表格数据清洗、分组汇总、销量利润统计实战
- day35_电商用户行为分析.py: 电商用户行为数据表，用户分层、行为频次、转化指标统计实战
- day36_数据的导入导出.py：CSV、JSON表格文件读取与DataFrame导出保存实操
- day37_缺失值的处理.py：空值查看、删除、填充等各类缺失值清洗方案
- day38_数据类型的转换.py：字段类型识别、类型转换、分类数据转换处理
- day39_数据变形.py：表格重塑、长宽表转换、合并拼接、透视表操作
- day40_数据筛选综合实战.py：多条件筛选、分组统计、聚合计算综合案例
- day41_时间数据处理.py          # pandas时间类型转换、时间索引、时间段筛选
- day42_分组聚合.py              # groupby分组、聚合函数、分组统计实战
- day43_金融体量数据分析.py      # 金融类表格数据清洗、指标计算综合练习
- day44_基础质量分析.py          # 数据质量检查、异常值简单识别处理
- day45_matplotlib折线图.py      # matplotlib基础折线绘制，数据分析可视化入门
- day46_matplotlib柱状图.py    # matplotlib柱状图绘制
- day47_matplotlib饼图.py      # matplotlib饼图绘制
- day48_matplotlib散点图.py    # matplotlib散点图绘制
- day49_轴线图.py              # matplotlib折线/轴线图绘制
- day50_综合案例.py            # pandas+matplotlib数据分析综合实战
#  综合实战项目
## project01_房地产市场分析
 [点击进入项目详情](./project01_房地产市场分析/README.md)
### 项目概述
基于真实房屋交易数据集完成完整探索性数据分析。
技术栈：Pandas数据清洗、NumPy数值运算，Matplotlib+Seaborn可视化。
围绕三大业务问题开展分析：
1. 房屋特征与房价相关性分析
2. 房价分布特征与极端值识别
3. 房屋朝向的价格溢价研究

### 项目工程特点
采用分层代码架构：数据清洗模块、统计计算模块、可视化模块、程序入口分离，规范工程化代码组织。
## 每日更新规则
1. 每日学习完成后新增对应dayXX文件，同步更新本README目录清单
2. 提交备注格式：`DayX + 当日学习知识点总结`
3. 仅上传手写练习代码，无复制粘贴网课示例，全部实操练习

## 学习路线规划
1. 阶段1：Numpy数组基础
2. 阶段2：Numpy矩阵运算、广播、合并分割
3. 阶段3：Pandas DataFrame、Series表格处理
4. 阶段4：数据清洗、可视化（大模型数据预处理基础）
5. 阶段5：实战项目
## 配套学习资源
B站 尚硅谷Python数据分析完整教程