import os
import json
import pandas as pd

# Load cable_with_fiber.csv
cable_fiber_info = pd.read_csv("cable_with_fiber.csv")  # 存储光纤的信息，光纤属于哪条光缆，事件个数有多少，结束位置是多少 等

event_type_mapping = {
    "1E9999LS {auto} reflection": 1,
    "0F9999LS {auto} loss/drop/gain": 2,
    "1S9999LS {auto} splice": 3,
    "1C9999LS {auto} connector": 4,
    "1C9999LS {auto} fiber end": 5,
    "0U9999LS {auto} event not identified": 6
}

max_events_num = 0
max_events_file = ''
Zero_Event_Fiber_flag = []

# Save updated cable_with_fiber.csv
cable_fiber_info.to_csv("cable_with_fiber.csv", index=False)
base_dir = "D:\\wzw\\移动-期刊\\code & data\\OTDR-all-json"

event_type_counter = 7  # 计数器，用于新的 event_type 映射

for folder_name in os.listdir(base_dir):
    folder_path = os.path.join(base_dir, folder_name)  # 存储当前访问的文件夹的路径，方便后面事件特征向量输出后的存储

    if os.path.isdir(folder_path):
        for json_file in os.listdir(folder_path):
            if json_file.endswith('.json'):
                json_path = os.path.join(folder_path, json_file)

                # Extract event features
                with open(json_path, 'r') as f:
                    data = json.load(f)

                event_features_all = []
                key_events_data = data.get('KeyEvents', {})
                num_events = key_events_data.get('num events', 0)
                event_num_fresh = 0
                events_number = 0
                end_dis = 0.0

                if num_events > 0:
                    for i in range(1, num_events + 1):
                        event = key_events_data.get('event {}'.format(i), {})
                        event_type = event.get('type', '')
                        if event_type not in event_type_mapping: # Update event_type_mapping with new event types
                            event_type_mapping[event_type] = event_type_counter
                            event_type_counter += 1
                        event_num_fresh += 1

                        # Replace 'refl loss' value if it's -2147483.647 with 0
                        # (先前采集的数据中有很多数据有这个数，或为异常值，但其值太大，实际操作中用0替代)
                        refl_loss = float(event.get('refl loss', 0))
                        if refl_loss == -2147483.647:
                            refl_loss = 0

                        event_features_all.append({
                            'event_type': event_type_mapping[event_type],
                            'distance': float(event.get('distance', 0)),
                            'refl loss': float(event.get('refl_loss', 0)),
                            'splice loss': float(event.get('splice loss', 0))
                        })

                        if event_type == "1E9999LS {auto} reflection":  # 这种事结束事件，结束事件后的事件即使存在也不考虑
                            events_number = event_num_fresh  # 真实的事件个数（剔除结束事件之后的事件）
                            end_dis = float(event.get('distance', 0))  # end事件对应的位置为光纤的长度
                            break  # Stop processing events if the "end" event_type is found

                else:
                    # If num_events is 0, set Zero_Event_Fiber_flag to the current JSON file name
                    Zero_Event_Fiber_flag = json_file

                # Get fiber number from the file name
                fiber_number = int(os.path.splitext(os.path.basename(json_file))[0].split('-')[0])

                # Find corresponding cable and fiber in cable_fiber_info DataFrame
                cable_index = cable_fiber_info[(cable_fiber_info['fiber_number'] == fiber_number)].index

                # Update cable_fiber_info DataFrame with events_number and end_distance
                cable_fiber_info.loc[cable_index, 'events_number'] = events_number
                cable_fiber_info.loc[cable_index, 'end_distance'] = end_dis

                output_folder = folder_path  # 提取的光纤事件特征向量文件的存储路径为当前处理的json文件的路径
                output_file = os.path.join(output_folder,
                                           os.path.splitext(os.path.basename(json_file))[0].replace("dump",
                                                                                                    "event") + '.dat')

                with open(output_file, 'w') as f:
                    for feature in event_features_all:
                        f.write(','.join(str(value) for value in feature.values()))
                        f.write('\n')

                print(f"Event features extracted and saved to {output_file}")

                if len(event_features_all) > max_events_num:
                    max_events_num = len(event_features_all)
                    max_events_file = json_file

# 输出最大的 "num events" 值和对应的文件名
print("Max num events:", max_events_num)
print("File with max num events:", max_events_file)

# 输出事件类型与映射关系
print("Event type mapping:")
for event_type, mapping in event_type_mapping.items():
    print(f"{event_type}: {mapping}")

target_event_type = "1F9999LS {auto} reflection"
files_with_target_event_type = [json_file for json_file in os.listdir(base_dir) if
                                target_event_type in open(os.path.join(base_dir, json_file)).read()]

output_file_count = len(files_with_target_event_type)

if output_file_count > 0:
    print(f"Files with event type '{target_event_type}':")
    for file in files_with_target_event_type:
        print(file)
else:
    print(f"No files found with event type '{target_event_type}'")

print("Zero_Event_Fiber_flag:", Zero_Event_Fiber_flag)
print("Number of output files:", output_file_count)
