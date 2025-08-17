import json

vad_data = {}
with open('vad_data_files/v-scores.txt') as f:
    temp = f.readlines()
    for line in temp:
        x = line.split()
        emotion = " ".join(x[:-1])
        value = x[-1]
        if emotion not in vad_data:
            vad_data[emotion] = {}
        vad_data[emotion]['v'] = float(value)*2-1
with open('vad_data_files/a-scores.txt') as g:
    temp = g.readlines()
    for line in temp:
        x = line.split()
        emotion = " ".join(x[:-1])
        value = x[-1]
        if emotion not in vad_data:
            vad_data[emotion] = {}
        vad_data[emotion]['a'] = float(value)*2-1
with open('vad_data_files/d-scores.txt') as h:
    temp = h.readlines()
    for line in temp:
        x = line.split()
        emotion = " ".join(x[:-1])
        value = x[-1]
        if emotion not in vad_data:
            vad_data[emotion] = {}
        vad_data[emotion]['d'] = float(value)*2-1

with open('vad_data.json', 'w') as file:
    json.dump(vad_data, file, indent=4)
