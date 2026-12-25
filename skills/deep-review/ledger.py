"""Remembers review findings between runs, one file per branch.

python3 ledger.py add FINDINGS.json        [{"file", "line", "title", "case", "fix", "rank"}, ...]; an "id" updates a known finding
python3 ledger.py list [--all]             open findings, or all of them, one line each
python3 ledger.py report                   open findings in full
python3 ledger.py set ID STATUS [REASON]   open | fixed | rejected | accepted

Run it from the repository under review. The files live in $NOTES_DIR/reviews, or in ~/.cache/deep-review.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys

STATUSES = ('open', 'fixed', 'rejected', 'accepted')
NEEDS_REASON = ('rejected', 'accepted')
RANKS = ('blocking', 'important', 'minor')
REQUIRED = ('file', 'title', 'case', 'rank')


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, check=True).stdout.strip()


def ledger_path():
    notes = os.environ.get('NOTES_DIR')
    root = pathlib.Path(notes) / 'reviews' if notes else pathlib.Path.home() / '.cache' / 'deep-review'
    checkout = pathlib.Path(git('rev-parse', '--path-format=absolute', '--git-common-dir')).parent
    repo = f'{checkout.name}-{hashlib.sha1(str(checkout).encode()).hexdigest()[:6]}'
    return root / repo / (re.sub(r'[^\w.-]+', '-', git('rev-parse', '--abbrev-ref', 'HEAD')) + '.json')


def load(path):
    return json.loads(path.read_text()) if path.exists() else {'findings': []}


def save(path, ledger):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + '\n')


def identity(finding):
    return finding['file'], re.sub(r'\W+', ' ', finding['title'].lower()).strip()


def show(finding):
    where = f"{finding['file']}:{finding['line']}" if finding.get('line') else finding['file']
    reason = f" ({finding['reason']})" if finding.get('reason') else ''
    return f"{finding['id']} [{finding['status']}{reason}] {finding['rank']} {where} - {finding['title']}"


def report(finding):
    return f"{show(finding)}\n  Case: {finding['case']}\n  Fix: {finding.get('fix') or '-'}\n"


def add(ledger, incoming):
    known = {identity(f): f for f in ledger['findings']}
    by_id = {f['id']: f for f in ledger['findings']}
    for new in incoming:
        if new.get('id') and new['id'] not in by_id:
            raise SystemExit(f"no finding {new['id']}: leave the id out of a new one")
        new['rank'] = str(new.get('rank', '')).lower()
        missing = [key for key in REQUIRED if not new.get(key)]
        if missing or new['rank'] not in RANKS:
            raise SystemExit(f"not a finding, needs {', '.join(REQUIRED)} and a rank of {'/'.join(RANKS)}: {new}")
    for new in incoming:
        old = by_id.get(new.get('id')) or known.get(identity(new))
        if old is None:
            old = {'id': f"R{len(ledger['findings']) + 1}", 'status': 'open'}
            ledger['findings'].append(old)
            known[identity(new)] = old
        elif old['status'] == 'fixed':
            old['status'] = 'open'
            old['reason'] = 'came back'
        old.update({key: value for key, value in new.items() if key not in ('id', 'status', 'reason')})
        print(show(old))
    ledger['commit'] = git('rev-parse', 'HEAD')
    ledger['reviewed_at'] = datetime.datetime.now().isoformat(timespec='minutes')


def set_status(ledger, finding_id, status, reason):
    if status not in STATUSES:
        raise SystemExit(f"status is one of {', '.join(STATUSES)}")
    if status in NEEDS_REASON and not reason:
        raise SystemExit(f'{status} needs a reason: the next run reads it')
    finding = next((f for f in ledger['findings'] if f['id'] == finding_id), None)
    if finding is None:
        raise SystemExit(f'no finding {finding_id}')
    finding['status'] = status
    finding['reason'] = reason
    print(show(finding))


def main(args):
    path = ledger_path()
    ledger = load(path)
    if args[:1] == ['add'] and len(args) == 2:
        add(ledger, json.loads(pathlib.Path(args[1]).read_text()))
        save(path, ledger)
    elif args[:1] == ['set'] and len(args) >= 3:
        set_status(ledger, args[1], args[2], ' '.join(args[3:]))
        save(path, ledger)
    elif args[:1] in (['list'], ['report']):
        rows = [f for f in ledger['findings'] if f['status'] == 'open' or '--all' in args]
        form = report if args[0] == 'report' else show
        print('\n'.join(form(f) for f in sorted(rows, key=lambda f: RANKS.index(f['rank']))) or 'nothing open')
        if ledger.get('commit'):
            print(f"last run: {ledger['reviewed_at']} at {ledger['commit'][:10]}")
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
