"""Facts about your Claude Code instructions. Read-only.

Usage: python3 audit.py --memory DIR --skills DIR [--repo CHECKOUT ...] [--always FILE ...] [--days 90]
"""
import argparse
import collections
import glob
import json
import os
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor

HOME = os.path.expanduser('~')
NAMED_FILE = re.compile(r'`((?:[\w@.-]+/)+[\w.-]+\.(?:ts|tsx|vue|js|mjs|go|md|sql|proto|json|ya?ml|sh|py|rs|java|rb))(?::\d+)?`')
CALL = r'"type":"tool_use","id":"[^"]+","name":'
USED = '|'.join([CALL + r'"mcp__[^"]+"', CALL + r'"Skill","input":\{"skill":"[^"]+"', r'<command-name>/?[^<]+'])

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('--memory', required=True)
parser.add_argument('--skills', default=f'{HOME}/.claude/skills')
parser.add_argument('--repo', action='append', default=[])
parser.add_argument('--always', action='append', default=[])
parser.add_argument('--days', type=int, default=90)
args = parser.parse_args()


def section(title, rows):
    print(f'\n== {title}: {len(rows) or "ok"}')
    for line in rows:
        print('  ', line)


def normal(name):
    return name.lower().removesuffix('.md').replace('-', '_').strip()


always = [f'{HOME}/.claude/CLAUDE.md', f'{args.memory}/MEMORY.md', *args.always]
sizes = [(path, os.path.getsize(path)) for path in always if os.path.exists(path)]
section('loaded in every chat, bytes', [f'{size:>7} {path.replace(HOME, "~")}' for path, size in sizes] + [f'{sum(size for _, size in sizes):>7} total'])

notes = {os.path.basename(path)[:-3]: open(path).read() for path in glob.glob(f'{args.memory}/*.md')}
linked = set(re.findall(r'\]\(([\w.-]+)\.md\)', notes.pop('MEMORY', '')))
skills = [os.path.basename(os.path.dirname(path)) for path in glob.glob(f'{args.skills}/*/SKILL.md')]
known = {normal(n) for n in [*notes, *skills]} | {normal(m) for text in notes.values() for m in re.findall(r'^name: *(.+)$', text, re.M)}
section('memories outside the index, never read', sorted(set(notes) - linked))
section('index links to no file', sorted(linked - set(notes)))
section('links between memories that lead nowhere', sorted({
    f'{name}: [[{link}]]' for name, text in notes.items() for link in re.findall(r'\[\[([^\]]+)\]\]', text) if normal(link) not in known and ':' not in link
}))

if args.repo:
    tails = set()
    for repo in args.repo:
        listed = subprocess.run(['git', '-C', os.path.expanduser(repo), 'ls-files'], capture_output=True, text=True).stdout.splitlines()
        tails |= {path[start:] for path in listed for start in [0, *(m.end() for m in re.finditer('/', path))]}
    texts = {f'memory/{name}': text for name, text in notes.items()}
    texts |= {path.replace(args.skills.rstrip('/') + '/', 'skills/'): open(path).read() for path in glob.glob(f'{args.skills}/*/*.md')}
    section('files named by instructions that no repository has', [f'{name}: {path}' for name, text in texts.items() for path in sorted(set(NAMED_FILE.findall(text))) if path not in tails])

cut = time.time() - args.days * 86400
logs = [path for path in glob.glob(f'{HOME}/.claude/projects/**/*.jsonl', recursive=True) if os.path.getmtime(path) > cut]


def scan(chunk):
    return subprocess.run(['grep', '-ohE', USED, *chunk], capture_output=True, text=True, errors='ignore').stdout


with ThreadPoolExecutor(4) as pool:
    found = ''.join(pool.map(scan, [logs[i:i + 60] for i in range(0, len(logs), 60)])).splitlines()
servers = collections.Counter(line.split('mcp__')[1].split('__')[0] for line in found if '"mcp__' in line)
used = collections.Counter(re.split(r'"|>/?', line.rstrip('"'))[-1] for line in found if '"mcp__' not in line)
settings_path = f'{HOME}/.claude/settings.json'
settings = json.load(open(settings_path)) if os.path.exists(settings_path) else {}
plugins = [name.split('@')[0] for name, on in settings.get('enabledPlugins', {}).items() if on]
section(f'calls per plugin in {args.days} days (0 may still add hooks or diagnostics)', sorted(
    f'{sum(n for k, n in used.items() if k.startswith(p + ":")) + sum(n for k, n in servers.items() if k.startswith("plugin_" + p)):>6} {p}' for p in plugins))
section('calls per tool server', [f'{n:>6} {name}' for name, n in servers.most_common()])
section('runs of your skills', sorted(f'{used[name]:>6} {name}' for name in skills))
