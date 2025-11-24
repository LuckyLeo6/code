import os
import json
import pandas as pd

Zero_Event_Fiber_flag = []


def extract_event_features(json_file):
    global Zero_Event_Fiber_flag
    with open(json_file, 'r') as f:
        data = json.load(f)

    event_features = []
    key_events_data = data.get('KeyEvents', {})
    num_events = key_events_data.get('num events', 0)
    event_num_fresh = 0
    events_number = 0
    end_dis = 0.0

    if num_events > 0:
        for i in range(1, num_events + 1):
            event = key_events_data.get('event {}'.format(i), {})
            event_type = event.get('type', '')
            event_num_fresh += 1

            # Replace 'refl loss' value if it's -2147483.647 with 0
            refl_loss = float(event.get('refl loss', 0))
            if refl_loss == -2147483.647:
                refl_loss = 0

            event_features.append({
                'event_type': event_type,
                'distance': float(event.get('distance', 0)),
                'refl loss': refl_loss,
                'splice loss': float(event.get('splice loss', 0))
            })

            if event_type == "1E9999LS {auto} reflection":
                events_number = event_num_fresh
                end_dis = float(event.get('distance', 0))
                break  # Stop processing events if the specified event_type is found

    else:
        # If num_events is 0, set Zero_Event_Fiber_flag to the current JSON file name
        Zero_Event_Fiber_flag = json_file

    return event_features, events_number, end_dis, Zero_Event_Fiber_flag


def process_json_file(json_file, event_type_mapping, cable_fiber_info):
    global max_events_num, max_events_file

    # Extract event features
    event_features_all, events_number, end_dis, Zero_Event_Fiber_flag = extract_event_features(json_file)

    # Get fiber number from the file name
    fiber_number = int(os.path.splitext(os.path.basename(json_file))[0].split('-')[0])

    # Find corresponding cable and fiber in cable_fiber_info DataFrame
    cable_index = cable_fiber_info[(cable_fiber_info['fiber_number'] == fiber_number)].index
    if not cable_index.empty:
        cable_name = cable_fiber_info.loc[cable_index, 'cable_name'].values[0]
        cable_fiber_info.loc[cable_index, 'file_name'] = cable_name

    # Update cable_fiber_info DataFrame with events_number and end_distance
    cable_fiber_info.loc[cable_index, 'events_number'] = events_number
    cable_fiber_info.loc[cable_index, 'end_distance'] = end_dis

    for event in event_features_all:
        event_type = event['event_type']
        if event_type not in event_type_mapping:
            event_type_mapping[event_type] = len(event_type_mapping) + 1

    output_folder = os.path.dirname(json_file)  # Set output_folder to the current folder
    output_file = os.path.join(output_folder, os.path.splitext(os.path.basename(json_file))[0].replace("dump", "event") + '.dat')

    with open(output_file, 'w') as f:
        event_data = [str(event_type_mapping[event['event_type']]) for event in event_features_all]
        f.write(','.join(event_data))

    print(f"Event features extracted and saved to {output_file}")

    if len(event_features_all) > max_events_num:
        max_events_num = len(event_features_all)
        max_events_file = json_file


# Load cable_with_fiber.csv
cable_fiber_info = pd.read_csv("cable_with_fiber.csv")

event_type_mapping = {}  # 事件类型映射

max_events_num = 0
max_events_file = ''

base_dir = "D:\\wzw\\移动-期刊\\code & data\\OTDR-all-json"

for folder_name in os.listdir(base_dir):
    folder_path = os.path.join(base_dir, folder_name)

    # Check if the item in the directory is a folder
    if os.path.isdir(folder_path):
        for json_file in os.listdir(folder_path):
            if json_file.endswith('.json'):
                json_path = os.path.join(folder_path, json_file)

                # Extract event features
                event_features_all, events_number, end_dis, Zero_Event_Fiber_flag = extract_event_features(json_path)

                # Get fiber number from the file name
                fiber_number = int(os.path.splitext(os.path.basename(json_file))[0].split('-')[0])

                # Find corresponding cable and fiber in cable_fiber_info DataFrame
                cable_index = cable_fiber_info[(cable_fiber_info['fiber_number'] == fiber_number)].index
                if not cable_index.empty:
                    cable_name = cable_fiber_info.loc[cable_index, 'cable_name'].values[0]
                    cable_fiber_info.loc[cable_index, 'file_name'] = cable_name

                # Update cable_fiber_info DataFrame with events_number and end_distance
                cable_fiber_info.loc[cable_index, 'events_number'] = events_number
                cable_fiber_info.loc[cable_index, 'end_distance'] = end_dis

                for event in event_features_all:
                    event_type = event['event_type']
                    if event_type not in event_type_mapping:
                        event_type_mapping[event_type] = len(event_type_mapping) + 1

                output_folder = folder_path  # Set output_folder to the current folder
                output_file = os.path.join(output_folder, os.path.splitext(json_file)[0].replace("dump", "event") + '.dat')

                with open(output_file, 'w') as f:
                    event_data = [str(event_type_mapping[event['event_type']]) for event in event_features_all]
                    f.write(','.join(event_data))

                print(f"Event features extracted and saved to {output_file}")

                if len(event_features_all) > max_events_num:
                    max_events_num = len(event_features_all)
                    max_events_file = json_file

# Save updated cable_with_fiber.csv
cable_fiber_info.to_csv("cable_with_fiber.csv", index=False)

# 输出最大的 "num events" 值和对应的文件名
print("Max num events:", max_events_num)
print("File with max num events:", max_events_file)

# 输出事件类型与映射关系
print("Event type mapping:")
for event_type, mapping in event_type_mapping.items():
    print(f"{event_type}: {mapping}")

target_event_type = "1F9999LS {auto} reflection"
files_with_target_event_type = [json_file for json_file in os.listdir(base_dir) if target_event_type in open(os.path.join(base_dir, json_file)).read()]

output_file_count = len(files_with_target_event_type)

if output_file_count > 0:
    print(f"Files with event type '{target_event_type}':")
    for file in files_with_target_event_type:
        print(file)
else:
    print(f"No files found with event type '{target_event_type}'")

print("Zero_Event_Fiber_flag:", Zero_Event_Fiber_flag)
print("Number of output files:", output_file_count)
