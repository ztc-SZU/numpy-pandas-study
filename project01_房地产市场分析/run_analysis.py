import sys
import io
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")
import pandas as pd
from analysis import analysis_A1
from visual import plot_A1
from analysis import analysis_A2
from visual import plot_A2
from analysis import analysis_A3
from visual import plot_A3

if __name__ == "__main__":
    # 读取清洗完成的数据
    df_clean = pd.read_csv("project01_房地产市场分析/data/clean_data.csv")

    # ========== 问题A1 执行 ==========
    corr_matrix, price_sort_result = analysis_A1(df_clean)
    print("A1-各特征对房价相关性排序：")
    print(price_sort_result)
    
    plot_A1(corr_matrix)
    print(" A1热力图已生成至output文件夹")

    # ========== 问题A2 执行 ==========
    price_stat = analysis_A2(df_clean)
    print("A2-房价描述性统计：")
    print(price_stat)

    plot_A2(df_clean)
    print("A2房价分布图已生成")

    # ========== 问题A3 执行 ==========
    toward_stat = analysis_A3(df_clean)
    print("A3-各朝向价格分组统计：")
    print(toward_stat)

    plot_A3(df_clean)
    print("A3朝向箱线图已生成")