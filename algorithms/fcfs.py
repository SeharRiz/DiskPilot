def fcfs(head, requests, max_track, direction='up'):
    '''First-Come, First-Served: serve requests in arrival order.'''
    order = list(requests)
    path = [head] + order
    total = 0
    for i in range(1, len(path)):
        total += abs(path[i] - path[i - 1])
    return {'order': order, 'path': path, 'total': total}
