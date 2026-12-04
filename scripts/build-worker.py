import json
import shutil
from pathlib import Path

dist = Path('dist')
client = dist / 'client'
server = dist / 'server'

client.mkdir(exist_ok=True)
server.mkdir(exist_ok=True)
for path in dist.iterdir():
    if path.name in {'.openai', 'client', 'server'}:
        continue
    if path.is_dir():
        shutil.copytree(path, client / path.name, dirs_exist_ok=True)
    else:
        shutil.copy2(path, client / path.name)

shutil.copy2('worker/index.mjs', server / 'index.js')
config = {
    'main': 'index.js',
    'compatibility_date': '2026-05-15',
    'assets': {'directory': '../client', 'binding': 'ASSETS', 'html_handling': 'drop-trailing-slash'},
}
(server / 'wrangler.json').write_text(json.dumps(config, indent=2) + '\n')
