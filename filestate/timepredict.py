"""
@Author: medovarsky.lubos@scheidt-bachmann.sk
"""

from datetime import datetime
from sys import stdout, stderr
import logging

log = logging.getLogger(__name__)
logging.basicConfig(stream=stderr, level=logging.WARNING)

JOBS_STAT: dict = {
    "start": None,
    "finish": None,
}

class ExecutionPredictionError(Exception):
    pass

class ExecutionTimePredictor:
    def __init__(self, timeout: int = 30):
        log.debug("ExecutionTimePredictor::__init__()")
        self.timeout = timeout
        self.proc_start = datetime.now()
        self.job_list = []
        self.job = None
        self.total_time = 0.0

    def job_started(self):
        log.debug("ExecutionTimePredictor::job_started()")
        if (self.job is not None
            and self.job['start'] is not None
            and self.job['finish'] is None
        ):
            raise ExecutionPredictionError('A job has already started')
        self.job = JOBS_STAT.copy()
        self.job["start"] = datetime.now()

    def job_finished(self):
        log.debug("ExecutionTimePredictor::job_finished()")
        if self.job['finish'] is not None:
            raise ExecutionPredictionError("A job has finished but finish time is set")
        self.job["finish"] = datetime.now()
        self.job_list.append(self.job)
        self.total_time += (self.job["finish"] - self.job["start"]).total_seconds()

    def average_job_time(self) -> float:
        log.debug("ExecutionTimePredictor::average_job_time()")
        if self.total_time > 0.0:
            average = self.total_time / len(self.job_list)
        else:
            average = 0.0
        log.debug(f"Average job time: {average}")
        return average

    def predict_enough_time(self, safety_factor: int = 2):
        log.debug("ExecutionTimePredictor::predict_enough_time()")
        if self.total_time > 0.0:
            job_time = self.average_job_time()
            result = self.total_time + (job_time * safety_factor) < self.timeout
            log.debug(f"result: {self.total_time} + ({job_time} * {safety_factor}) < {self.timeout} = {result}")
        else:
            log.debug(f"total_time is zero, assuming result = True")
            result =  True
        return result
