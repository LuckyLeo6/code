import os
import json

max_events_num = 0  # 用于存储最大的 "num events" 值
max_events_file = ''  # 用于存储拥有最大的 "num events" 值的文件名


def extract_event_features(json_file):
    global max_events_num, max_events_file  # 声明为全局变量
    with open(json_file, 'r') as f:
        data = json.load(f)

    event_features = []
    key_events_data = data.get('KeyEvents', {})
    num_events = key_events_data.get('num events', 0)
    if num_events > max_events_num:
        max_events_num = num_events  # 更新最大的 "num events" 值
        max_events_file = json_file

    if num_events > 0:
        for i in range(1, num_events + 1):
            events_num_fresh = 0
            event = key_events_data.get('event {}'.format(i), {})
            event_type = event.get('type', '')
            event_features.append({
                'event_type': event_type,
                'distance': float(event.get('distance', 0)),
                'refl_loss': float(event.get('refl loss', 0)),
                'splice_loss': float(event.get('splice loss', 0))
            })

    return event_features


json_files = [file for file in os.listdir() if file.endswith('.json')]

event_type_mapping = {}  # 事件类型映射
event_features_all = []

for json_file in json_files:
    with open(json_file, 'r') as f:
        data = json.load(f)
        key_events_data = data.get('KeyEvents', {})
        num_events = key_events_data.get('num events', 0)
        if num_events > max_events_num:
            max_events_num = num_events  # 更新最大的 "num events" 值
            max_events_file = json_file

        if num_events > 0:
            for i in range(1, num_events + 1):
                event = key_events_data.get('event {}'.format(i), {})
                event_type = event.get('type', '')
                if event_type not in event_type_mapping:
                    event_type_mapping[event_type] = len(event_type_mapping) + 1
                event_features_all.append({
                    'event_type': event_type_mapping[event_type],
                    'distance': float(event.get('distance', 0)),
                    'refl_loss': float(event.get('refl loss', 0)),
                    'splice_loss': float(event.get('splice loss', 0))
                })

for json_file in json_files:
    output_file = os.path.splitext(json_file)[0].replace("dump", "event") + '.dat'
    event_features = extract_event_features(json_file)

    with open(output_file, 'w') as f:
        event_data = []
        for event in event_features:
            event_data.append(str(event_type_mapping[event['event_type']]))
            event_data.append(str(event['distance']))
            event_data.append(str(event['refl_loss']))
            event_data.append(str(event['splice_loss']))
        f.write(','.join(event_data))

    print(f"Event features extracted and saved to {output_file}")

# 输出最大的 "num events" 值和对应的文件名
print("Max num events:", max_events_num)
print("File with max num events:", max_events_file)

# 输出事件类型与映射关系
print("Event type mapping:")
for event_type, mapping in event_type_mapping.items():
    print(f"{event_type}: {mapping}")

target_event_type = "1F9999LS {auto} reflection"
files_with_target_event_type = []
output_file_count = 0

for json_file in json_files:
    with open(json_file, 'r') as f:
        data = json.load(f)
        key_events_data = data.get('KeyEvents', {})
        num_events = key_events_data.get('num events', 0)

        if num_events > 0:
            for i in range(1, num_events + 1):
                event = key_events_data.get('event {}'.format(i), {})
                event_type = event.get('type', '')
                if event_type == target_event_type:
                    files_with_target_event_type.append(json_file)
                    output_file_count += 1

if output_file_count > 0:
    print(f"Files with event type '{target_event_type}':")
    for file in files_with_target_event_type:
        print(file)
else:
    print(f"No files found with event type '{target_event_type}'")

print("Number of output files:", output_file_count)


