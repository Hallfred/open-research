"""Discover four-entry cover templates, writing JSON only to standard output."""
import ctypes
import json
import re

from experiments.four import witness
from verification.four_cover import P, bind, check_cover, template


def discover():
    to_string = bind('point_to_str', P, P)
    free_string = ctypes.CDLL(None).free
    free_string.argtypes = (P,)
    free_string.restype = None
    data = []
    traversal = check_cover([])
    extra = None
    while True:
        try:
            point = traversal.send(extra)
        except StopIteration:
            return data
        address = to_string(point)
        text = ctypes.string_at(address).decode()
        free_string(address)
        values = list(map(int, re.findall(r'-?\d+', text)))
        if len(values) != 17:
            raise ValueError(text)
        events = tuple(zip(values[:4], values[4:8]))
        jobs = witness(events, values[7]+2, stop_at=6)
        if not jobs or len(jobs) > 6:
            raise ArithmeticError((events, jobs))
        extra = template(jobs)
        data.append(jobs)


if __name__ == '__main__':
    print('[\n'+',\n'.join('  '+json.dumps(row) for row in discover())+'\n]')
