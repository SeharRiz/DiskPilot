from .fcfs import fcfs
from .sstf import sstf
from .scan import scan
from .cscan import cscan

ALGORITHMS = {
    'FCFS': fcfs,
    'SSTF': sstf,
    'SCAN': scan,
    'C-SCAN': cscan,
}
