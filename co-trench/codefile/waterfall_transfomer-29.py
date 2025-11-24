import os
import pandas as pd

# 设置路径
folder_path = r"D:\德科立\两组振动数据\dfvs1"
output_file = r"D:\德科立\两组振动数据\waterfall_dfvs1.csv"

# 初始化一个DataFrame用于存放提取的数值
waterfall_df = pd.DataFrame()

# 遍历文件夹下所有csv文件
for root, dirs, files in os.walk(folder_path):
    for file in files:
        if file.endswith(".csv"):
            file_path = os.path.join(root, file)
            # 读取csv文件
            df = pd.read_csv(file_path)
            # 查找位置大于51的行索引
            idx = df[df['位置'] > 51].index
            # 如果存在位置大于51的行，则截取到该行之前的数据
            if not idx.empty:
                df = df.iloc[:idx[0]]
            # 将强度列转换为行向量，并转置
            data = df['强度'].values.reshape(1, -1)
            # 将转置后的数据添加到结果DataFrame中
            waterfall_df = pd.concat([waterfall_df, pd.DataFrame(data)], axis=0, ignore_index=True)

# 将结果保存为CSV文件
waterfall_df.to_csv(output_file, index=False, header=False)
