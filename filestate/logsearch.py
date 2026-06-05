"""
@Author: medovarsky.lubos@scheidt-bachmann.sk
"""

from sys import argv
import os
from json import loads, dumps
from re import compile, match, Pattern
from filestate.filestate import FILE_STATE
from sys import stdout, stderr
import logging
from filestate.timepredict import ExecutionTimePredictor
from argparse import Namespace, ArgumentParser
import unittest

log = logging.getLogger(__name__)
logging.basicConfig(stream=stderr, level=logging.WARNING)

STATE_FILE = 'prev_state.json'

class LogProcessor:
    def search_patterns(self, line: str, file_basename: str) -> None:
        log.debug('LogProcessor::search_patterns()')
        """Implement this method in your derived class"""
        pass

    def __reset_input_state(self, log_dir: str, output_file: str):
        log.debug(f'LogProcessor::__reset_input_state({log_dir}, {output_file})')
        self.log_dir: str = log_dir
        self.output_file: str = output_file

    def __init__(self, log_dir: str, args: Namespace, etp: ExecutionTimePredictor):
        log.debug(f'LogProcessor::__init__({log_dir}, {args.summary})')
        self.args = args
        self.__reset_input_state(log_dir, args.summary)
        self.out_fd = open(args.summary, "w")
        self.curr_state = {}
        self.log_files: list = []
        self.etp = etp
        try:
            self.prev_states = loads(open(self.args.json, 'r').read())
        except IOError:
            self.prev_states = FILE_STATE.copy()

    # this method has to clean up whole state except results
    def search_log_files(self, ext: str|Pattern = '.log') -> bool:
        log.debug(f'LogProcessor::search_log_files({ext})')
        found = []
        if issubclass(str, ext.__class__):
            found = sorted(
                [os.path.join(self.log_dir, f) for f in os.listdir(self.log_dir) if f.endswith(ext) ]
            )
        elif issubclass(Pattern, ext.__class__):
            found = sorted(
                [os.path.join(self.log_dir, f) for f in os.listdir(self.log_dir) if ext.match(f) ]
            )
        log.debug(f'LogProcessor::search_log_files() found {len(found)} files: {found}')
        self.log_files.extend(found)
        log.debug(f'LogProcessor::search_log_files() total files found {len(found)}')
        return len(found) > 0

    def store_state(self):
        log.debug('LogProcessor::store_state()')
        try:
            open(self.args.json, 'w').write(dumps(self.curr_state, indent=2))
        except IOError as e:
            log.error(f"Could not write to '{self.args.json}': {e}")


def get_arg_parser() -> ArgumentParser:
    parser = ArgumentParser(
        prog=os.path.basename(argv[0]),
        description='A check to detect SAM Card connection errors in Korsika logs',
        epilog='S&B FCS, Monitoring Platform Team, Lubos Medovarsky')
    parser.add_argument('-t', '--test', action='store_true')
    parser.add_argument('-g', '--debug', default=True, action='store_true')
    parser.add_argument('-d', '--directory', default='.\\logs')
    parser.add_argument('-j', '--json', default=STATE_FILE)
    parser.add_argument('-s', '--summary', default='summary.log')
    parser.add_argument('-p', '--disable-time-predictor', default=True, action='store_true')
    parser.add_argument('-c', '--disable-file-caching', default=True, action='store_true')
    return parser

if __name__ == '__main__':
    unittest.main()
