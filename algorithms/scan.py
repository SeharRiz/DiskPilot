def scan(head, requests, max_track, direction='up'):
    '''SCAN: move one way to the disk end, then reverse.'''

    if not requests:
        return {'order': [], 'path': [head], 'total': 0}

    if direction == 'up':
        first = sorted(r for r in requests if r >= head)
        second = sorted(
            (r for r in requests if r < head),
            reverse=True
        )
        end = max_track
    else:
        first = sorted(
            (r for r in requests if r <= head),
            reverse=True
        )
        second = sorted(r for r in requests if r > head)
        end = 0

    path = [head]
    total = 0

    for track in first + [end] + second:
        if track != path[-1]:
            total += abs(track - path[-1])
            path.append(track)

    return {
        'order': first + second,
        'path': path,
        'total': total
    }
