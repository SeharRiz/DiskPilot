import json
import subprocess


def get_disk_info():
    '''Return a list of dicts (name, size, type, mountpoint) from lsblk.'''
    try:
        result = subprocess.run(
            ['lsblk', '-J', '-o', 'NAME,SIZE,TYPE,MOUNTPOINT'],
            capture_output=True, text=True, check=True,
        )
        devices = json.loads(result.stdout)['blockdevices']
    except (FileNotFoundError, subprocess.CalledProcessError,
            json.JSONDecodeError, KeyError):
        return []

    rows = []

    def walk(items, level=0):
        for item in items:
            prefix = '└ ' if level else ''
            rows.append({
                'Name': prefix + item.get('name', ''),
                'Size': item.get('size', ''),
                'Type': item.get('type', ''),
                'Mountpoint': item.get('mountpoint') or '',
            })
            walk(item.get('children', []), level + 1)

    walk(devices)
    return rows
