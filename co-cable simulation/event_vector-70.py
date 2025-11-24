import os
import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.models import Sequential

# 禁用GPU以确保在CPU上运行
os.environ['CUDA_VISIBLE_DEVICES'] = '-1'
tf.config.set_visible_devices([], 'GPU')
os.environ['TF_FORCE_GPU_ALLOW_GROWTH'] = 'false'

# 定义LSTM模型
def create_lstm_model(input_shape, output_size, lstm_units=64, lstm_layers=1):
    model = Sequential()
    for _ in range(lstm_layers):
        model.add(LSTM(lstm_units, input_shape=input_shape, return_sequences=True))  # 如果有多个LSTM层，除了最后一层，其他层需要返回序列
    model.add(LSTM(lstm_units))  # 最后一层不需要返回整个序列
    model.add(Dense(output_size))
    model.compile(loss='mean_squared_error', optimizer='adam')
    return model

# 获取OTDR曲线数据
def get_otdr_event_data(base_dir):
    curve_data = pd.DataFrame(columns=["Folder Name", "File Name", "Event Data"])
    input_lengths = []

    for filename in os.listdir(base_dir):
        if filename.endswith('.dat'):
            file_path = os.path.join(base_dir, filename)
            with open(file_path, 'r') as file:
                data = file.read().strip()
                if data:
                    event_data = [float(value) for value in data.split(',')]
                    curve_data = curve_data.append(
                        {"Folder Name": base_dir, "File Name": filename, "Event Data": event_data},
                        ignore_index=True
                    )
                    input_lengths.append(len(event_data))

    return curve_data, input_lengths

# 创建OTDR-Curve文件夹及子文件夹
output_base_folder = r'D:\wzw\移动-期刊\新建文件夹\OTDR-Event'
if not os.path.exists(output_base_folder):
    os.makedirs(output_base_folder)


# 获取OTDR曲线数据
base_dir = r'D:\wzw\OFC 2024\event'
curve_data, input_lengths = get_otdr_event_data(base_dir)
print(f'Number of event data files: {len(curve_data)}')
# 设定LSTM模型参数
desired_output_size = 4
model = create_lstm_model(input_shape=(None, 1), output_size=desired_output_size, lstm_units=128, lstm_layers=4)

# 处理每个样本
output_base_folder = r'D:\wzw\移动-期刊\新建文件夹\OTDR-Event'
for i in range(len(curve_data)):
    curve = np.array(curve_data.iloc[i]["Event Data"])
    input_length = input_lengths[i]
    # model = create_lstm_model(input_shape=(input_length, 1), output_size=desired_output_size, lstm_units=128, lstm_layers=4)
    feature_vector = model.predict(curve.reshape(1, input_length, 1))
    folder_name = curve_data.iloc[i]["Folder Name"]
    file_name = curve_data.iloc[i]["File Name"]
    output_file_path = os.path.join(output_base_folder, folder_name, f'{file_name}-event.dat')
    os.makedirs(os.path.dirname(output_file_path), exist_ok=True)
    np.savetxt(output_file_path, feature_vector)

print("Feature vectors generated and saved.")
