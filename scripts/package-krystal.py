import subprocess
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1]
output = Path(sys.argv[1]).resolve()
subprocess.run([sys.executable, 'build.py'], cwd=root, check=True)

with ZipFile(output, 'w', compression=ZIP_DEFLATED) as archive:
    for item in sorted((root / 'dist').rglob('*')):
        path = item.relative_to(root / 'dist')
        if item.is_file() and path.parts[0] not in {'.htaccess', '.openai', 'client', 'server'}:
            archive.write(item, path)
    for item in sorted((root / 'migration' / 'krystal').iterdir()):
        archive.write(item, item.name)

with ZipFile(output) as archive:
    assert archive.testzip() is None
