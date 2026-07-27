import matplotlib.pyplot as plt
import seaborn as sns
import os
plt.rcParams["font.sans-serif"] = ["SimHei"]    # 黑体
plt.rcParams["axes.unicode_minus"] = False      # 解决负号显示异常
def plot_A1(corr_matrix):
    """A1问题:绘制特征相关性热力图"""
    os.makedirs("output", exist_ok=True)
    plt.figure(figsize=(5,5))
    sns.heatmap(corr_matrix, cmap='coolwarm')
    plt.title('房屋特征相关性热力图')
    plt.tight_layout()
    # 保存图片到output文件夹
    plt.savefig("project01_房地产市场分析/output/A1_corr_heatmap.png", dpi=300)
    plt.close() # 释放画布，防止多张图重叠

def plot_A2(df):
    """A2问题:房价分布直方图(kde)"""
    os.makedirs("output", exist_ok=True)
    
    plt.figure(figsize=(6,4))
    sns.histplot(data=df,x='price',bins=10,kde=True)
    plt.title("房价整体分布直方图")
    plt.xlabel("房价")
    plt.ylabel("数量")
    plt.tight_layout()
    
    plt.savefig("project01_房地产市场分析/output/A2_price_dist.png", dpi=300)
    plt.close()

def plot_A3(df):
    """A3问题:不同朝向房价箱线图"""
    os.makedirs("output", exist_ok=True)

    plt.figure(figsize=(14,5))
    sns.boxplot(x='toward', y='price', data=df)
    plt.title("不同朝向房价箱线图")
    plt.xlabel("房屋朝向")
    plt.ylabel("房价")
    plt.tight_layout()

    plt.savefig("project01_房地产市场分析/output/A3_toward_box.png", dpi=300)
    plt.close()