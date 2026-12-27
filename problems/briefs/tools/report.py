"""An agent's last hand-back out of this session's transcript, as a file: report.py <agentId> <out.md>"""
import glob, json, os, sys
# the transcripts of this project, newest first: the session id changes when a session starts again
SRCS = sorted(glob.glob(os.path.expanduser('~/.claude/projects/-home-glowo-Programming-lunabitat/*.jsonl')), key=os.path.getmtime, reverse=True)[:6]
agent, out = sys.argv[1:3]
mark, found = f'<agent-' + f'message from="{agent}">', None
def texts(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from texts(v)
    elif isinstance(o, list):
        for v in o: yield from texts(v)
for src in SRCS:
    for line in open(src):
        if agent in line and 'Subagent hand-back' in line:
            for t in texts(json.loads(line)):
                if mark in t and 'The report follows:' in t: found = t
    if found: break
t = found[found.index(mark):]; t = t[t.index('The report follows:') + 20:]; t = t[:t.index('</agent-' + 'message>')]
t = '\n'.join(x[2:] if x.startswith('  ') else x for x in t.splitlines()).strip() + '\n'
open(out, 'w').write(t); print(len(t.split()), 'words')
