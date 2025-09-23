# fcd_to_json.py
import xml.etree.ElementTree as ET
import json

tree = ET.parse('fcd.xml')
root = tree.getroot()

frames = []
for ts in root.findall('timestep'):
    time_attr = ts.get('time')
    time = float(time_attr) if time_attr is not None else None
    vehicles = []
    for v in ts.findall('vehicle'):
        vehicles.append({
            'id': v.get('id'),
            'x': float(v.get('x')),
            'y': float(v.get('y')),
            'angle': float(v.get('angle')) if v.get('angle') is not None else 0.0,
            'speed': float(v.get('speed')) if v.get('speed') is not None else 0.0
        })
    frames.append({'time': time, 'vehicles': vehicles})

with open('frames.json', 'w') as f:
    json.dump(frames, f)
print("Wrote frames.json ({} frames)".format(len(frames)))