#!/usr/bin/env python3
"""Bundle llama.cpp documentation into Markdown files for language models."""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / 'docs'
STUB_RE = re.compile(r'^<!-- redirect stub: \S+ -> \S+ -->$', re.M)
SECTION_ORDER = ['llm', 'adr', 'guides', 'reference', 'architecture', 'issues']
COMPACT_SECTIONS = ['llm', 'guides']


def section_of(path):
    rel = path.relative_to(DOCS).as_posix()
    if '/' not in rel:
        return 'README'
    return rel.split('/')[0]


def sources():
    files = []
    agents = ROOT / 'AGENTS.md'
    if agents.exists():
        files.append(agents)
    for path in DOCS.rglob('*.md'):
        if STUB_RE.search(path.read_text(encoding='utf-8')):
            continue
        files.append(path)
    def key(path):
        if path == agents:
            return (0, 0, '')
        sec = 'README' if path.parent == DOCS else section_of(path)
        try:
            pos = SECTION_ORDER.index(sec)
        except ValueError:
            pos = len(SECTION_ORDER)
        return (1, pos, path.relative_to(ROOT).as_posix())
    return sorted(files, key=key)


def bundle(paths):
    parts = []
    for path in paths:
        parts.append('<!-- source: %s -->' % path.relative_to(ROOT).as_posix())
        parts.append(path.read_text(encoding='utf-8').strip('\n'))
        parts.append('')
    return '\n'.join(parts).rstrip('\n') + '\n'


def slug(text):
    text = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = re.sub(r'`([^`]*)`', r'\1', text)
    text = text.lower().strip()
    text = ''.join(c for c in text if c.isalnum() or c in ' -_')
    return text.replace(' ', '-')


def anchors(path):
    text = path.read_text(encoding='utf-8', errors='replace')
    result = set(re.findall(r'<a\s+id="([^"]+)"', text))
    counts = {}
    for line in text.splitlines():
        m = re.match(r'^(#{1,6})\s+(.*)$', line)
        if m:
            s = slug(m.group(2))
            n = counts.get(s, 0)
            counts[s] = n + 1
            result.add(s if n == 0 else '%s-%d' % (s, n))
    return result


def check_links(paths):
    errors = []
    checked = 0
    for path in paths:
        text = path.read_text(encoding='utf-8', errors='replace')
        for lineno, line in enumerate(text.splitlines(), 1):
            for label, link in re.findall(r'\[([^\]\n]+)\]\(([^)]+)\)', line):
                if label == '&':
                    continue
                target = link.split()[0]
                checked += 1
                if target.startswith(('http://', 'https://', 'mailto:', 'data:')):
                    continue
                if target.startswith('#'):
                    frag = slug(target[1:])
                    if frag and frag not in anchors(path):
                        errors.append('%s:%d: missing anchor %s' % (path.relative_to(ROOT), lineno, link))
                    continue
                file_part, _, frag = target.partition('#')
                if not file_part:
                    continue
                resolved = (path.parent / file_part).resolve()
                if not resolved.exists():
                    errors.append('%s:%d: missing file %s' % (path.relative_to(ROOT), lineno, link))
                elif frag and resolved.suffix == '.md' and slug(frag) not in anchors(resolved):
                    errors.append('%s:%d: missing anchor %s' % (path.relative_to(ROOT), lineno, link))
    return checked, errors


def check_template(paths):
    errors = []
    checked = 0
    for path in paths:
        if path == ROOT / 'AGENTS.md' or path == ROOT / 'README.md' or path == DOCS / 'ops.md':
            continue
        checked += 1
        text = path.read_text(encoding='utf-8')
        for field in ('**Who it is for:**', '**Prerequisites:**', '## Related pages'):
            if field not in text:
                errors.append('%s: missing %s' % (path.relative_to(ROOT), field))
        if not re.search(r'^# ', text, re.M):
            errors.append('%s: missing title' % path.relative_to(ROOT))
    return checked, errors


def run_check(paths):
    link_count, link_errors = check_links(paths)
    template_count, template_errors = check_template(paths)
    print('checked %d links and %d page templates' % (link_count, template_count))
    for error in link_errors + template_errors:
        print(error)
    return 1 if link_errors or template_errors else 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description='Bundle AGENTS.md and docs/**/*.md into llm-kb.md and llm-kb.compact.md.')
    parser.add_argument('--check', action='store_true',
                        help='validate links and page templates without writing files')
    args = parser.parse_args(argv)
    paths = sources()
    if args.check:
        return run_check(paths)
    compact = [p for p in paths if p == ROOT / 'AGENTS.md' or p == DOCS / 'README.md' or
               section_of(p) in COMPACT_SECTIONS or p == DOCS / 'adr/index.md']
    (ROOT / 'llm-kb.md').write_text(bundle(paths), encoding='utf-8')
    (ROOT / 'llm-kb.compact.md').write_text(bundle(compact), encoding='utf-8')
    print('wrote llm-kb.md (%d sources) and llm-kb.compact.md (%d sources)' % (len(paths), len(compact)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
