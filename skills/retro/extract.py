"""The user's own messages from local Claude Code transcripts. Usage: python3 extract.py <since YYYY-MM-DD> <out.json>"""
import datetime
import glob
import json
import os
import re
import sys

since, out_path = sys.argv[1], sys.argv[2]
since_ts = datetime.datetime.fromisoformat(since).timestamp()
SKIP = ('<command-', '<local-command', '<task-notification', 'Base directory for this skill', 'This session is being continued')
INJECTED = re.compile(r'<(system-reminder|ide_[a-z_]+)>.*?</\1>', re.S)


def text_of(content):
    if isinstance(content, str):
        return content
    if any(block.get('type') == 'tool_result' for block in content):
        return ''
    return ''.join(block.get('text', '') for block in content if block.get('type') == 'text')


messages, seen = [], set()
for path in glob.glob(os.path.expanduser('~/.claude/projects/*/*.jsonl')):
    if os.path.getmtime(path) < since_ts:
        continue
    raw = open(path, errors='ignore').read()
    if 'command-name>/retro<' in raw:
        continue
    last_reply = ''
    for line in raw.splitlines():
        try:
            entry = json.loads(line)
        except ValueError:
            continue
        message = entry.get('message')
        if entry.get('isSidechain') or entry.get('isMeta') or not isinstance(message, dict):
            continue
        text = INJECTED.sub('', text_of(message.get('content') or '')).strip()
        if message.get('role') == 'assistant':
            last_reply = text or last_reply
            continue
        sent = entry.get('timestamp', '')[:16]
        key = (sent, text[:80])
        if entry.get('type') != 'user' or not text or sent < since or text.startswith(SKIP) or key in seen:
            continue
        seen.add(key)
        messages.append({
            'session': os.path.basename(path)[:8], 'project': path.split('/')[-2], 'at': sent, 'text': text[:1500],
            'reply_length': len(last_reply), 'reply_tail': last_reply[-300:].replace('\n', ' '),
        })

messages.sort(key=lambda m: m['at'])
json.dump(messages, open(out_path, 'w'), ensure_ascii=False)
print(len(messages), 'messages since', since)
