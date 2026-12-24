#!/usr/bin/env python3
"""Fail if a notary certificate uses bracket boxes instead of square boxes.
Use: check_notary_boxes.py FILE [FILE...]   (exit 1 = bad file found)
     check_notary_boxes.py --hook           (Claude Code PreToolUse, exit 2 = block)"""
import json, os, re, subprocess, sys, zipfile

BAD = re.compile(r'(\[\s{0,3}[xX]?\s{0,3}\]|\{\s{0,3}\}|\(\s{1,3}\))\s*'
                 r'(physical\s+presence|online\s+notari|personally\s+known|has\s+produced|produced\s+ident)', re.I)

def text_of(path):
    low = path.lower()
    try:
        if low.endswith('.pdf'):
            try:
                return subprocess.run(['pdftotext', path, '-'], capture_output=True, text=True, timeout=30).stdout
            except FileNotFoundError:
                from pypdf import PdfReader
                return '\n'.join(p.extract_text() or '' for p in PdfReader(path).pages)
        if low.endswith('.docx'):
            x = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8', 'ignore')
            return re.sub(r'<[^>]+>', '', x.replace('</w:p>', '\n'))
        if low.endswith(('.txt', '.md', '.html', '.htm')):
            return open(path, encoding='utf-8', errors='ignore').read()
    except Exception:
        pass  # unreadable: do not block delivery
    return ''

def hook():
    d = json.load(sys.stdin)
    ti = d.get('tool_input') or {}
    base = d.get('cwd') or '.'
    paths = list(ti.get('files') or [])
    b64 = ti.get('base64Content') or ''
    if b64.startswith('sha256:'):
        paths.append(b64.split(':', 2)[2])
    bad = [p for p in paths if BAD.search(text_of(os.path.join(base, p)))]
    if BAD.search(ti.get('textContent') or ''):
        bad.append(ti.get('title') or 'text upload')
    if bad:
        print('NOTARY SQUARE BOXES: bracket boxes in a notary certificate in: ' + ', '.join(bad)
              + '. Replace them with the square box character U+2610 (see .claude/skills/notary-block/SKILL.md).',
              file=sys.stderr)
        sys.exit(2)

if __name__ == '__main__':
    if sys.argv[1:] == ['--hook']:
        try:
            hook()
        except SystemExit:
            raise
        except Exception:
            sys.exit(0)
    else:
        bad = [p for p in sys.argv[1:] if BAD.search(text_of(p))]
        for p in sys.argv[1:]:
            print(('BRACKETS  ' if p in bad else 'ok        ') + p)
        sys.exit(1 if bad else 0)
