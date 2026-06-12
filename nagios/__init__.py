from enum import IntEnum
from dataclasses import dataclass
# Nagios exit codes
class NagiosExitCode(IntEnum):
    OK: int = 0
    WARNING: int = 1
    ERROR: int = 2
    CRITICAL: int = 2
    UNKNOWN: int = 3


@dataclass
class NagiosMetric(object):
    return_code: int
    message: str
    metrics: dict

    def __init__(self, return_code: NagiosExitCode, message: str, metrics: dict = None):
        self.return_code: NagiosExitCode = return_code
        self.message: str = message
        self.metrics: dict = metrics

    def __str__(self):
        s = self.message
        if self.metrics is not None and len(self.metrics) > 0:
            x = []
            for k, v in self.metrics.items():
                x.append(f"{k}={v}")
            m = ";".join(x)
            s = f"{s}|{m}"
        return s