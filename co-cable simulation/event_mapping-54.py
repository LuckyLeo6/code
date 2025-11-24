import os
import json


def extract_event_features(json_file):
    with open(json_file, 'r') as f:
        data = json.load(f)

    event_features = []
    key_events_data = data.get('KeyEvents', {})
    num_events = key_events_data.get('num events', 0)
    if num_events > 0:
        event_type_mapping = {
            "1E9999LS {auto} reflection": 1,
            "0F9999LS {auto} loss/drop/gain": 2,
            "1S9999LS {auto} splice": 3,
            "1C9999LS {auto} connector": 4,
            "1C9999LS {auto} fiber end": 5,
            "0U9999LS {auto} event not identified": 6
        }
        event_type_counter = 7

        for i in range(1, num_events + 1):
            event = key_events_data.get('event {}'.format(i), {})
            event_type = event.get('type', '')
            if event_type not in event_type_mapping:
                event_type_mapping[event_type] = event_type_counter
                event_type_counter += 1

            event_features.append({
                'event_type': event_type_mapping[event_type],
                'distance': float(event.get('distance', 0)),
                'refl_loss': float(event.get('refl loss', 0)),
                'splice_loss': float(event.get('splice loss', 0))
            })

    return event_features


# 获取当前文件夹中的所有 JSON 文件
json_files = [file for file in os.listdir() if file.endswith('.json')]

for json_file in json_files:
    # 将文件名的扩展名改为 .dat
    output_file = os.path.splitext(json_file)[0] + '.dat'
    event_features = extract_event_features(json_file)

    # 将事件特征值列表保存为 .dat 文件
    with open(output_file, 'w') as f:
        for feature in event_features:
            f.write(','.join(str(value) for value in feature.values()))
            f.write('\n')

    print(f"Event features extracted and saved to {output_file}")
