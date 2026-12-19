"""Generate isolated review packets from a fixed paper and code snapshot."""
import hashlib
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'fc9e1a0421fced5832d34f6bd54a708458e63d27'
BRIEFS = 'a5a7ebcbc9130137dbf0ff9d8dd5a9fc763b71d4'
OUTPUT = ROOT / 'build/ev/review'
CODE = ['preview.py'] + ['verification/' + name + '.py' for name in (
    'calendars', 'check', 'common_prefix', 'game', 'test_notice', 'test_preview')]


def snapshot(path, revision=BASE):
    return subprocess.check_output(
        ['git', 'show', f'{revision}:problems/ev/{path}'], cwd=ROOT)


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    paper = snapshot('notice-paper.typ')
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / 'notice-paper.typ'
        src.write_bytes(paper)
        subprocess.run(['typst', 'compile', src.name, 'notice-paper.pdf'],
                       cwd=tmp, check=True)
        pdf = src.with_suffix('.pdf').read_bytes()
    manifest = []
    for role in ('derivation', 'adversarial', 'implementation', 'priority'):
        prompt = snapshot(f'review/{role}.md', BRIEFS).decode()
        prompt += '\n' + snapshot('review/report.md', BRIEFS).decode()
        prompt += f'\nPacket ID EV1-{role}\n'
        files = {'START.md': prompt.encode()}
        if role != 'derivation':
            files.update({'notice-paper.typ': paper, 'notice-paper.pdf': pdf})
        if role == 'implementation':
            files.update({name: snapshot(name) for name in CODE})
        archive = OUTPUT / f'{role}.zip'
        with ZipFile(archive, 'w', compression=ZIP_DEFLATED) as packet:
            for name, data in files.items():
                packet.writestr(name, data)
        manifest.append(f'{hashlib.sha256(archive.read_bytes()).hexdigest()}  {archive.name}')
    (OUTPUT / 'SHA256SUMS').write_text('\n'.join(manifest) + '\n', encoding='ascii')


if __name__ == '__main__':
    main()
