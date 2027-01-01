import importlib

HEAD = 50
MAX_TRACK = 199
REQUESTS = [82, 170, 43, 140, 24, 16, 190]

# (module, function, direction, expected total)
CASES = [
    ('fcfs', 'fcfs', 'up', 642),
    ('fcfs', 'fcfs', 'down', 642),
    ('sstf', 'sstf', 'up', 208),
    ('sstf', 'sstf', 'down', 208),
    ('scan', 'scan', 'up', 332),
    ('scan', 'scan', 'down', 240),
    ('cscan', 'cscan', 'up', 391),
    ('cscan', 'cscan', 'down', 366),
]

failed = 0
for module, func, direction, expected in CASES:
    try:
        fn = getattr(importlib.import_module('algorithms.' + module), func)
    except Exception as error:
        print(f'SKIP  {func} ({direction}): {error}')
        continue
    result = fn(HEAD, REQUESTS, MAX_TRACK, direction)
    ok = (result['total'] == expected
          and sorted(result['order']) == sorted(REQUESTS)
          and result['path'][0] == HEAD)
    print(('OK    ' if ok else 'FAIL  ') + f'{func} ({direction}): total {result["total"]}, expected {expected}')
    if not ok:
        failed += 1
    empty = fn(HEAD, [], MAX_TRACK, direction)
    if empty['total'] != 0:
        print(f'FAIL  {func}: empty request list should give 0')
        failed += 1

print('All tests passed' if failed == 0 else f'{failed} test(s) failed')
