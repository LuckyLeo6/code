import os
import scipy.io as scio
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from mpl_toolkits.mplot3d import Axes3D

# 定义样本类型的路径字典
sample_paths = 'D:/德科立/两组振动数据/waterfall_dfvs.csv'

sample_data = pd.read_csv(sample_paths)

sample_name = sample_paths.split('/')[-1].split('.')[0]  # 使用路径中倒数第一部分作为事件名称
print("sample_name:", sample_name)

output_folder = 'D:/wzw/移动-期刊/OE中文/图表/德科立'

# 对样本数据进行缩放，让样本中的中值映射到0
# 找到样本数据的最大值和最小值
max_value = np.max(sample_data)
print("max_value:", max_value)
min_value = np.min(sample_data)
print("min_value:", min_value)

# 计算数据的跨度
span = max_value - min_value
print("span:", span)


shift_factor = (max_value + min_value) / 2
print("shift_factor:", shift_factor)

# 将样本数据进行平移
shifted_data = sample_data - shift_factor


# 绘制时间-空间图
plt.imshow(shifted_data.T, aspect='auto', cmap='winter', origin='lower', extent=[0, 548, 0, 50])

# 设置坐标轴标签和刻度的字体为新罗马字体
plt.xlabel('Time points(a.u.)', fontname='Times New Roman', fontsize=30)
plt.ylabel('Spatial points(a.u.)', fontname='Times New Roman', fontsize=30)
plt.gca().tick_params(axis='both', which='major', labelsize=28, direction='out', pad=8)
for tick in plt.gca().get_xticklabels():
    tick.set_fontname('Times New Roman')
for tick in plt.gca().get_yticklabels():
    tick.set_fontname('Times New Roman')

# 设置颜色条的字体为新罗马字体
cbar = plt.colorbar(label='Vibration Intensity(a.u.)')
# cbar.ax.tick_params(labelsize=22)  # 设置颜色条刻度的字体大小
cbar.ax.yaxis.label.set_fontname('Times New Roman')  # 设置颜色条标签的字体
cbar.ax.yaxis.label.set_fontsize(30)  # 设置颜色条标签的字体大小
# 设置颜色条的刻度标签字体为新罗马字体
cbar.ax.tick_params(axis='y', labelsize=28, direction='out', pad=5)
for tick in cbar.ax.get_yticklabels():
    tick.set_fontname('Times New Roman')

# 生成文件名并保存图像
filename = f"{sample_name}_2D_time_space_plot_winter.png"
output_path = os.path.join(output_folder, filename)
plt.savefig(output_path, dpi=300)  # 保存为PNG格式，设置分辨率为300dpi

plt.show()