# import pandas as pd
# import numpy as np
# import os
# import re  # Import regex module
#
# # 读取positive_pairs.csv和negative_pairs.csv
# positive_pairs_path = "positive_pairs_0520.csv"
# negative_pairs_path = "negative_pairs_0520.csv"
#
# positive_pairs_df = pd.read_csv(positive_pairs_path)
# negative_pairs_df = pd.read_csv(negative_pairs_path)
#
# # 设置新生成数据的保存路径
# output_path_positive = "/home/honghaoyan/DavidKing/co-cable_recognition/0520_test/1_co-cable-fiber-pair"
# output_path_negative = "/home/honghaoyan/DavidKing/co-cable_recognition/0520_test/0_non-co-cable-fiber-pair"
#
# # 创建保存路径
# os.makedirs(output_path_positive, exist_ok=True)
# os.makedirs(output_path_negative, exist_ok=True)
#
#
# # 定义函数提取光缆和光纤编号
# def extract_identifiers(file_path):
#     match = re.search(r'cable(\d+)/(\d+)_strength', file_path)
#     if match:
#         cable_id = match.group(1)
#         fiber_id = match.group(2)
#         return f"cable{cable_id}-{fiber_id}"
#     return None
#
#
# # 处理正样本对
# for index, row in positive_pairs_df.iterrows():
#     file1_path = row['fiber1']
#     file2_path = row['fiber2']
#
#     # 提取标识符
#     id1 = extract_identifiers(file1_path)
#     id2 = extract_identifiers(file2_path)
#
#     # 读取样本数据
#     df1 = pd.read_csv(file1_path, header=None, sep='\t', dtype=float)
#     df2 = pd.read_csv(file2_path, header=None, sep='\t', dtype=float)
#
#     data1 = df1.iloc[:, 0].values
#     data2 = df2.iloc[:, 0].values
#
#     # 确定新样本数据长度
#     max_length = max(len(data1), len(data2))
#
#     # 补零
#     data1 = np.pad(data1, (0, max_length - len(data1)))
#     data2 = np.pad(data2, (0, max_length - len(data2)))
#
#     # 生成新样本数据
#     new_data = np.abs(data1 - data2)
#
#     # 生成输出文件名
#     output_file_name = f'{id1}_{id2}.xlsx'
#     output_file_path = os.path.join(output_path_positive, output_file_name)
#
#     # 保存为xlsx文件
#     pd.DataFrame(new_data).to_excel(output_file_path, index=False)
#     print("正样本任务完成:", output_file_name)
#
# # 处理负样本对类似
# for index, row in negative_pairs_df.iterrows():
#     file1_path = row['fiber1']
#     file2_path = row['fiber2']
#
#     # 提取标识符
#     id1 = extract_identifiers(file1_path)
#     id2 = extract_identifiers(file2_path)
#
#     # 读取样本数据
#     df1 = pd.read_csv(file1_path, header=None, sep='\t', dtype=float)
#     df2 = pd.read_csv(file2_path, header=None, sep='\t', dtype=float)
#
#     data1 = df1.iloc[:, 0].values
#     data2 = df2.iloc[:, 0].values
#
#     # 确定新样本数据长度
#     max_length = max(len(data1), len(data2))
#
#     # 补零
#     data1 = np.pad(data1, (0, max_length - len(data1)))
#     data2 = np.pad(data2, (0, max_length - len(data2)))
#
#     # 生成新样本数据
#     new_data = np.abs(data1 - data2)
#
#     # 生成输出文件名
#     output_file_name = f'n{id1}_{id2}.xlsx'
#     output_file_path = os.path.join(output_path_negative, output_file_name)
#
#     # 保存为xlsx文件
#     pd.DataFrame(new_data).to_excel(output_file_path, index=False)
#     print("负样本任务完成:", output_file_name)
#
# print("所有任务完成")

import pandas as pd
import numpy as np
import os
import re  # Import regex module

# 读取positive_pairs.csv和negative_pairs.csv
positive_pairs_path = "/home/honghaoyan/DavidKing/co-cable_recognition/positive_pairs_qujing_cable_data_selected.csv"
negative_pairs_path = "/home/honghaoyan/DavidKing/co-cable_recognition/negative_pairs_qujing_cable_data_selected.csv"

positive_pairs_df = pd.read_csv(positive_pairs_path)
negative_pairs_df = pd.read_csv(negative_pairs_path)

# 设置新生成数据的保存路径
output_path_positive = "/home/honghaoyan/DavidKing/co-cable_recognition/0520_test/1_co-cable-fiber-pair"
output_path_negative = "/home/honghaoyan/DavidKing/co-cable_recognition/0520_test/0_non-co-cable-fiber-pair"

# 创建保存路径
os.makedirs(output_path_positive, exist_ok=True)
os.makedirs(output_path_negative, exist_ok=True)

# 定义函数提取光缆和光纤编号
def extract_identifiers(file_path):
    match = re.search(r'/(\d+)/(\d+_strength)', file_path)
    if match:
        cable_id = match.group(1)
        fiber_id = match.group(2)
        return f"{cable_id}_{fiber_id}"
    return None

# 处理正样本对
for index, row in positive_pairs_df.iterrows():
    file1_path = row['fiber1']
    file2_path = row['fiber2']

    # 提取标识符
    id1 = extract_identifiers(file1_path)
    id2 = extract_identifiers(file2_path)

    # 读取样本数据
    df1 = pd.read_csv(file1_path, header=None, sep='\t', dtype=float)
    df2 = pd.read_csv(file2_path, header=None, sep='\t', dtype=float)

    data1 = df1.iloc[:, 0].values
    data2 = df2.iloc[:, 0].values

    # 确定新样本数据长度
    max_length = max(len(data1), len(data2))

    # 补零
    data1 = np.pad(data1, (0, max_length - len(data1)))
    data2 = np.pad(data2, (0, max_length - len(data2)))

    # 生成新样本数据
    new_data = np.abs(data1 - data2)

    # 生成输出文件名
    output_file_name = f'{id1}_with_{id2}.xlsx'
    output_file_path = os.path.join(output_path_positive, output_file_name)

    # 保存为xlsx文件
    pd.DataFrame(new_data).to_excel(output_file_path, index=False)
    print("正样本任务完成:", output_file_name)

# 处理负样本对类似
for index, row in negative_pairs_df.iterrows():
    file1_path = row['fiber1']
    file2_path = row['fiber2']

    # 提取标识符
    id1 = extract_identifiers(file1_path)
    id2 = extract_identifiers(file2_path)

    # 读取样本数据
    df1 = pd.read_csv(file1_path, header=None, sep='\t', dtype=float)
    df2 = pd.read_csv(file2_path, header=None, sep='\t', dtype=float)

    data1 = df1.iloc[:, 0].values
    data2 = df2.iloc[:, 0].values

    # 确定新样本数据长度
    max_length = max(len(data1), len(data2))

    # 补零
    data1 = np.pad(data1, (0, max_length - len(data1)))
    data2 = np.pad(data2, (0, max_length - len(data2)))

    # 生成新样本数据
    new_data = np.abs(data1 - data2)

    # 生成输出文件名
    output_file_name = f'n{id1}_with_{id2}.xlsx'
    output_file_path = os.path.join(output_path_negative, output_file_name)

    # 保存为xlsx文件
    pd.DataFrame(new_data).to_excel(output_file_path, index=False)
    print("负样本任务完成:", output_file_name)

print("所有任务完成")
