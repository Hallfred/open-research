"""Build the EV2 recheck from committed forward files and the EV2 brief."""
from hashlib import sha256
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from package import BASE, CODE, ROOT, snapshot

REVISION = '767d81090355434e174d5e46bda5d9b08bc72da5'
EV2 = '1547f974fa062e4fb50aef61640e3d32318eb974'
BRIEF = '36cb7c032c662b133da61326d192f9a505c552a2'
FILES = ['notice-paper.typ', *CODE, 'verification/test_extensions.py']


def changes(before, after):
    paths = ['problems/ev/' + name for name in FILES]
    return subprocess.check_output(
        ['git', 'diff', '--no-ext-diff', before, after, '--', *paths], cwd=ROOT)


def main():
    files = {name: snapshot(name, EV2) for name in FILES}
    files['START.md'] = snapshot('review/extensions.md', BRIEF)
    files['recheck.md'] = snapshot('review/recheck.md', REVISION)
    files['revision.diff'] = changes(BASE, REVISION)
    files['extensions.diff'] = changes(REVISION, EV2)
    with TemporaryDirectory() as tmp:
        src = Path(tmp) / 'notice-paper.typ'
        src.write_bytes(files[src.name])
        subprocess.run(['typst', 'compile', src.name, 'notice-paper.pdf'],
                       cwd=tmp, check=True)
        files['notice-paper.pdf'] = src.with_suffix('.pdf').read_bytes()
    output = ROOT / 'build/ev/ev2'
    output.mkdir(parents=True, exist_ok=True)
    archive = output / 'recheck.zip'
    with ZipFile(archive, 'w', compression=ZIP_DEFLATED) as packet:
        for name, data in files.items():
            packet.writestr(name, data)
    (output / 'SHA256SUMS').write_text(
        f'{sha256(archive.read_bytes()).hexdigest()}  {archive.name}\n', encoding='ascii')


if __name__ == '__main__':
    main()
