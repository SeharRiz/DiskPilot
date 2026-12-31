def sstf(head, requests, max_track, direction='up'):
    '''Shortest Seek Time First: always serve the closest pending request.'''
    pending = list(requests)
    order = []
    path = [head]
    current = head
    total = 0
    while pending:
        nearest = min(pending, key=lambda r: abs(r - current))
        total += abs(nearest - current)
        current = nearest
        order.append(nearest)
        path.append(nearest)
        pending.remove(nearest)
    return {'order': order, 'path': path, 'total': total}
