import pandas as pd
import matplotlib.pyplot as plt
def bijiao(file_TG,file_N_TG,name,threshold_TG,threshold_N_YG):
    # 读取CSV文件
    df1 = pd.read_csv(file_TG)
    df2 = pd.read_csv(file_N_TG)


    # 将二维数据转换为1维数据
    data1 = df1.values.flatten()
    data2 = df2.values.flatten()

    # 设置阈值
    threshold1 = threshold_TG
    threshold2 = threshold_N_YG

    # 筛选满足条件的数据
    filtered_data1 = data1[data1 > threshold1]
    filtered_data2 = data2[data2 < threshold2]

    # 使用相同的数据长度作为x轴的数据
    x1 = range(len(filtered_data1))
    x2 = range(len(filtered_data2))

    # 创建散点图
    plt.scatter(x1, filtered_data1, c='blue', label='TG')
    plt.scatter(x2, filtered_data2, c='red', label='N-tg')

    # 添加图例和标题
    plt.legend()
    plt.title('Scatter Plot with Threshold')
    plt.xlabel('Index')
    plt.ylabel('Value')
    plt.savefig(format(name))
    # 显示图形
    plt.show()

bijiao('euclidean_matrix.csv','NG_euclidean_matrix.csv','欧氏',50,50)
bijiao('cosine_matrix.csv','NG_cosine_matrix.csv','余弦',0.5,0.80)
