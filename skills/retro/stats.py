"""One metrics row per week, and candidate corrections. Usage: python3 stats.py <msgs.json> <corrections.txt> [patterns.json]"""
import collections
import datetime
import json
import os
import re
import statistics
import sys

messages = json.load(open(sys.argv[1]))
words = json.load(open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'patterns.json')))
APPROVAL = re.compile(words['approval'], re.I)
CORRECTION = re.compile(words['correction'], re.I)
LONG_REPLY, WALL_OF_TEXT, LONG_MESSAGE = 1500, 3000, 1000


def week_of(sent):
    day = datetime.date.fromisoformat(sent[:10])
    return (day - datetime.timedelta(days=day.weekday())).isoformat()


def percent(part, whole):
    return round(100 * part / whole) if whole else 0


def row(group):
    replies = [m['reply_length'] for m in group if m['reply_length']]
    approvals = [m for m in group if APPROVAL.match(m['text'])]
    result = {
        'messages': len(group),
        'sessions': len({m['session'] for m in group}),
        'interrupts': sum(m['text'].startswith('[Request interrupted') for m in group),
        'median_reply': int(statistics.median(replies)) if replies else 0,
        'replies_over_3000_pct': percent(sum(n > WALL_OF_TEXT for n in replies), len(replies)),
        'quick_yes_after_long_pct': percent(sum(m['reply_length'] > LONG_REPLY for m in approvals), len(approvals)),
        'numbered_answers': sum(bool(re.search(r'^\s*1[.)]\s', m['text'], re.M)) for m in group),
    }
    for name, pattern in words['metrics'].items():
        result[name] = sum(bool(re.search(pattern, m['text'], re.I)) for m in group if len(m['text']) < LONG_MESSAGE)
    return result


weeks = collections.defaultdict(list)
for message in messages:
    weeks[week_of(message['at'])].append(message)
rows = {week: row(group) for week, group in sorted(weeks.items())}
if rows:
    columns = list(next(iter(rows.values())))
    print('| week of | ' + ' | '.join(columns) + ' |')
    print('|---' * (len(columns) + 1) + '|')
    for week, values in rows.items():
        print(f'| {week} | ' + ' | '.join(str(values[c]) for c in columns) + ' |')

with open(sys.argv[2], 'w') as out:
    for m in messages:
        if len(m['text']) < LONG_MESSAGE and CORRECTION.search(m['text']):
            out.write(f"--- {m['at']} {m['session']} {m['project']} reply_length={m['reply_length']}\nBEFORE: {m['reply_tail'][-250:]}\nUSER: {m['text'][:600]}\n")
