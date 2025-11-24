import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 自定义函数来确定每个位置的显示格式
def format_value(val):
    if val.is_integer():
        return f"{int(val)}"
    else:
        return f"{val:.3f}"

# 读取 Excel 文件，并指定数据类型为字符串
data = pd.read_excel("D:/tonggou/集成判决-同沟.xlsx", header=None, dtype=str)

# 将数据转换为浮点数类型
data = data.astype(float)

# 创建热力图，并加粗显示每个数值
plt.figure(figsize=(8, 3))
heatmap = sns.heatmap(data, cmap='coolwarm', annot=True, fmt='', annot_kws={"fontname": "Times New Roman", "fontsize": 14}, vmin=-0.5, vmax=1.5, xticklabels=False, yticklabels=False, cbar=False)

# 使用自定义的格式函数
for i, text in enumerate(heatmap.texts):
    val = float(text.get_text())
    row = i // data.shape[1]  # 获取当前文本所在的行数
    col = i % data.shape[1]   # 获取当前文本所在的列数
    if row in [0, 1, 2, 3] and col in [1, 3, 5, 7]:
        text.set_text(f"{int(val)}")

    if row == data.shape[0] - 1:  # 最后一行
        # 将值转换为百分比格式，并显示到小数点后一维
        text.set_text(f"{val*100:.1f}%")
        # 设置文本颜色为黑色
        text.set_color('black')
        # 设置字体为粗体
        text.set_weight('bold')
        # 计算单元格的位置并居中
        text.set_position((text.get_position()[0] + 0.5, text.get_position()[1]))

    if row == 4 and col in [1, 3, 5, 7]:  # 第五行的第2,4,6,8列不显示
        text.set_text('')

    if row == 3:  # 第四行
        text.set_weight('bold')

plt.show()





# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
#
# # 自定义函数来确定每个位置的显示格式
# def format_value(val):
#     if val.is_integer():
#         return f"{int(val)}"
#     else:
#         return f"{val:.3f}"
#
# # 读取 Excel 文件，并指定数据类型为字符串
# data = pd.read_excel("D:/tonggou/集成判决-非同沟.xlsx", header=None, dtype=str)
#
# # 将数据转换为浮点数类型
# data = data.astype(float)
#
# # 创建热力图，并加粗显示每个数值
# plt.figure(figsize=(8, 3))
# heatmap = sns.heatmap(data, cmap='coolwarm', annot=True, fmt='', annot_kws={"fontname": "Times New Roman", "fontsize": 14}, vmin=-0.5, vmax=1.5, xticklabels=False, yticklabels=False, cbar=False)
#
# # 使用自定义的格式函数，并设置行索引为第4行、第8行、第12行的文本颜色为蓝色，其余为黑色
# for i, text in enumerate(heatmap.texts):
#     val = float(text.get_text())
#     text.set_text(format_value(val))
#     if (i // data.shape[1]) in [3, 4]:  # 第四行、第八行、第十二行
#         text.set_color('black')
#         text.set_weight('bold')
#     else:
#         text.set_color('black')
#
# plt.show()
#






