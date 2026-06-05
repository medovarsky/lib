"""
@Author: medovarsky.lubos@scheidt-bachmann.sk
"""

import os
import logging
import unittest
from sys import stdout, stderr
from io import SEEK_END
from hashlib import sha256

log = logging.getLogger(__name__)
logging.basicConfig(stream=stderr, level=logging.WARNING)

HASH_BLOCK_SIZE: int = 512

FILE_STATE: dict = {
    "size": 0,
    "start_hash": "",
    "end_hash": "",
    "issues": None,
}

def calc_hash(block):
    hl = sha256()
    hl.update(block)
    result = hl.hexdigest()
    return result

class FileState:
    # filepath always exists as a result of os.listdir(), access is non handled
    def __init__(self, filepath: str, prev_state: dict|None = None):
        log.debug('Initializing FileState')
        self.dir = os.path.dirname(filepath)
        self.file = os.path.basename(filepath)
        self.curr_state = FILE_STATE.copy()
        self.curr_state['size'] = os.stat(filepath).st_size
        self.hash_file_end()
        self.hash_file_begin()
        if prev_state:
            self.prev_state = prev_state.copy()
        else:
            self.prev_state = FILE_STATE.copy()

    def __repr__(self):
        fp = os.path.join(self.dir, self.file)
        return f'{self.__class__.__name__}({fp})'

    def current_state(self) -> dict:
        return self.curr_state

    def hash_file_begin(self):
        block = open(os.path.join(self.dir, self.file), "rb").read(HASH_BLOCK_SIZE)
        self.curr_state["start_hash"] = calc_hash(block)

    def hash_file_end(self):
        with open(os.path.join(self.dir, self.file), "rb") as fd:
            fd.seek(-HASH_BLOCK_SIZE, SEEK_END)
            block = fd.read(HASH_BLOCK_SIZE)
        self.curr_state["end_hash"] = calc_hash(block)

    def changed(self) -> bool:
        same = (self.curr_state["size"] == self.prev_state['size']
                and (self.curr_state["end_hash"] == self.prev_state["end_hash"])
                and (self.curr_state["start_hash"] == self.prev_state["start_hash"]))
        log.debug(f'FileState::changed(same={same})')
        return not same


if __name__ == '__main__':
    unittest.main()