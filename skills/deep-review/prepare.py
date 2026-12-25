"""Prepares a change for deep-review: a diff with real line numbers, split into parts, and the lenses it calls for.

python3 prepare.py [--base origin/main] [--since COMMIT] [--out DIR] [--part-lines 1500]

Run it from the repository under review. Uncommitted changes to tracked files are included. New files must be added to git (`git add -N`) to be seen.
"""
import argparse
import collections
import json
import pathlib
import re
import subprocess
import tempfile

LEFT_OUT = re.compile(r'(^|/)(generated|vendor|dist|node_modules|__snapshots__)/|\.(lock|snap|min\.js|svg|png|jpg|pdf)$|(^|/)(pnpm-lock\.yaml|package-lock\.json|go\.sum)$|\.pb\.\w+$')
TEST = re.compile(r'(^|/)(tests?|__tests__|e2e)/|[._](test|spec)\.\w+$|_test\.\w+$')
ALWAYS = ['Intent', 'Correctness']
SIGNS = {
    'Half done': r'transaction|commit|publish|emit\(|outbox|set\w*Status',
    'Twice': r'idempoten|retry|approve|publish|payment|@Post\(|webhook|callback|consumer|@Processor|jobId|onDuplicate|ON CONFLICT|ON DUPLICATE',
    'At once': r'transaction|FOR UPDATE|\block\b|Promise\.all|mutex|goroutine|go func|cron|@Interval|findOrCreate|upsert',
    'Across services': r'grpc|https?\.|fetch\(|axios|publish|event.?bus|Client\b|\.proto',
    'Transient or final': r'catch\b|except\b|fetch\(|axios|onError|Error\(|response\.|timeout|retry|\.catch\(|rescue|if err',
    'Callers': r'^[-+].*(export |public |def |func |rpc |message |interface |enum |@(Get|Post|Put|Patch|Delete)\()',
    'Access': r'guard|permission|role|auth|token|tenant|@(Get|Post|Put|Patch|Delete)\(|router\.|rpc ',
    'Input as code': r'SELECT |INSERT |UPDATE |query\(|\braw\(|exec\(|spawn|innerHTML|v-html|dangerouslySet|RegExp\(|redirect\(',
    'Real data, real size': r'SELECT |\.find|findMany|createQueryBuilder|JOIN|IN \(|limit|offset',
    'Exact numbers': r'amount|price|balance|rate|currency|toFixed|parseFloat|Decimal|round',
    'Copies': r'^\+.*(const [A-Z_]{4,}|function |cache|def |class )',
    'Place and weight': r'^\+.*(class |interface |function |def |func )',
    'Screen state': r'\.vue\b|useState|useEffect|useQuery|router\.|onError|watch\(|ref\(|computed\(|onMounted|setInterval|addEventListener',
    'Secrets and signals': r'log(ger)?\.|console\.|metric|counter|SIGTERM|onModuleDestroy',
}
MIGRATION = re.compile(r'(^|/)migrations?/|\.sql$')


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, check=True, errors='replace').stdout


def numbered(patch):
    """Prints before each line its number in the new version of the file."""
    rows, line = [], None
    for text in patch.splitlines():
        if text.startswith('diff --git'):
            line = None
        header = re.match(r'@@ -\d+(?:,\d+)? \+(\d+)', text)
        if header:
            line = int(header.group(1))
            rows.append(text)
        elif line is None or text.startswith(('-', '\\')):
            rows.append(f'      {text}')
        else:
            rows.append(f'{line:>5} {text}')
            line += 1
    return '\n'.join(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--base', default='origin/main')
    parser.add_argument('--since')
    parser.add_argument('--out')
    parser.add_argument('--part-lines', type=int, default=1500)
    args = parser.parse_args()

    start = args.since or git('merge-base', args.base, 'HEAD').strip()
    root = git('rev-parse', '--show-toplevel').strip()
    out = pathlib.Path(args.out or tempfile.mkdtemp(prefix='deep-review-'))
    out.mkdir(parents=True, exist_ok=True)

    read, tests, left_out = [], [], []
    for row in git('-C', root, 'diff', '--numstat', '--no-renames', start).splitlines():
        added, removed, path = row.split('\t', 2)
        size = 0 if added == '-' else int(added) + int(removed)
        (left_out if added == '-' or LEFT_OUT.search(path) else tests if TEST.search(path) else read).append((path, size))

    folders = collections.defaultdict(list)
    for path, size in read:
        folders['/'.join(path.split('/')[:4][:-1]) or '.'].append((path, size))
    parts = [[]]
    for _, group in sorted(folders.items()):
        if parts[-1] and sum(s for _, s in parts[-1]) + sum(s for _, s in group) > args.part_lines:
            parts.append([])
        for item in group:
            if parts[-1] and sum(s for _, s in parts[-1]) + item[1] > args.part_lines:
                parts.append([])
            parts[-1].append(item)

    summary = {'from': start, 'to': git('rev-parse', 'HEAD').strip(), 'source': root, 'out': str(out), 'parts': []}
    for number, part in enumerate((p for p in parts if p), 1):
        patch = git('-C', root, 'diff', '--no-renames', '--unified=8', start, '--', *(path for path, _ in part))
        (out / f'part-{number}.diff').write_text(numbered(patch) + '\n')
        changed = '\n'.join(line for line in patch.splitlines() if re.match(r'[-+](?![-+])', line))
        lenses = ALWAYS + [name for name, sign in SIGNS.items() if re.search(sign, changed, re.I | re.M)]
        lenses += ['Migrations'] if any(MIGRATION.search(path) for path, _ in part) else []
        summary['parts'].append({
            'diff': f'part-{number}.diff', 'lines': sum(size for _, size in part), 'files': [path for path, _ in part], 'lenses': lenses + ['Tests'],
        })
    summary['tests'] = [path for path, _ in tests]
    summary['left_out'] = [path for path, _ in left_out]
    (out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
