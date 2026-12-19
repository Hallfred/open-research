"""Try dropping one family at a time. Never changes the stored certificate."""
import json
import os
from pathlib import Path
import subprocess

from verification.four_smt import premise, exclusions


def reduce_cover(fleets):
    families = list(exclusions(fleets))
    kept = list(range(len(families)))
    with subprocess.Popen([os.environ.get('Z3', 'z3'), '-in', '-smt2'],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as process:
        def send(line):
            print(line, file=process.stdin, flush=True)

        for line in premise():
            send(line)
        for i, formula in enumerate(families):
            send(f'(declare-const use{i} Bool)')
            send(f'(assert (=> use{i} {formula}))')
        for i in range(len(families)):
            active = ' '.join(f'use{j}' for j in kept if j != i)
            send(f'(check-sat-assuming ({active}))')
            status = process.stdout.readline().strip()
            if status == 'unsat':
                kept.remove(i)
            elif status != 'sat':
                raise RuntimeError(status)
        send('(exit)')
    if process.returncode:
        raise RuntimeError(process.returncode)
    return kept


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[1]/'verification'/'four_fleets.json'
    print(reduce_cover(json.loads(path.read_text())))
