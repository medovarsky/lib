"""
@Author: medovarsky.lubos@scheidt-bachmann.sk
"""

from .filestate import FILE_STATE, FileState
from .logsearch import LogProcessor, STATE_FILE
from .timepredict import ExecutionTimePredictor, ExecutionPredictionError
from sys import argv

def test() -> int:
    # perform an automated testing
    result = 0
    # do all tests:
    # for test in tests
    return result

if __name__ == '__main__':
    if len(argv) == 2 and argv[1] in ['-t', '--test',]:
        exit(test())
