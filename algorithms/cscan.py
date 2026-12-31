COUNT_JUMP = True


def cscan(head, requests, max_track, direction='up'):
    '''C-SCAN: move to disk end, jump, then continue.'''

    if not requests:
        return {'order': [], 'path': [head], 'total': 0}

    if direction == 'up':
        first = sorted(r for r in requests if r >= head)
        second = sorted(r for r in requests if r < head)
        end, start = max_track, 0
    else:
        first = sorted(
            (r for r in requests if r <= head),
            reverse=True
        )
        second = sorted(
            (r for r in requests if r > head),
            reverse=True
        )
        end, start = 0, max_track

    path = [head]
    total = 0

    def go(track, counted=True):
        nonlocal total
        if track != path[-1]:
            if counted:
                total += abs(track - path[-1])
            path.append(track)

    for track in first:
        go(track)

    go(end)

    if second:
        go(start, counted=COUNT_JUMP)
        for track in second:
            go(track)

    return {
        'order': first + second,
        'path': path,
        'total': total
    }
