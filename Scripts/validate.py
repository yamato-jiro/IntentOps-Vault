"""Read-only validation of independent Intent files. Python 3.10+, PyYAML."""
import argparse
from pathlib import Path
import re
import sys
import yaml

class UniqueLoader(yaml.SafeLoader):
    pass

def unique_mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if key in result:
            raise ValueError(f"duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node)
    return result
UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)

def validate(root):
    errors, records = [], {}
    for path in sorted((root / 'Intents').rglob('*.md')):
        label = str(path.relative_to(root))
        def err(message): errors.append(f'{label}: {message}')
        try:
            text = path.read_text(encoding='utf-8-sig')
            m = re.match(r'\A---\s*\n(.*?)\n---[ \t]*(?:\n|$)', text, re.S)
            if not m: raise ValueError('missing frontmatter')
            data = yaml.load(m[1], Loader=UniqueLoader)
            if not isinstance(data, dict): raise ValueError('frontmatter must be mapping')
            uid = data.get('id')
            if not isinstance(uid, str) or not uid.strip() or uid.startswith('REPLACE-'):
                err('invalid or missing id'); continue
            if uid in records: err(f'duplicate id {uid}'); continue
            records[uid] = (label, data)
            kind = data.get('type')
            completed, disposition = data.get('completed'), data.get('disposition')
            if kind not in ('objective','means'): err('invalid type')
            if type(completed) is not bool: err('completed must be boolean')
            if disposition not in ('normal','cancelled','obsolete'): err('invalid disposition')
            if completed is True and disposition != 'normal': err('completed conflicts with disposition')
            if 'status' in data: err('legacy status must be migrated')
            if kind == 'objective':
                if disposition == 'obsolete': err('objective cannot be obsolete')
                if data.get('stage') not in ('inbox','someday','active'): err('invalid/missing objective stage')
                if data.get('mode') not in ('achievement','maintenance','recurring'): err('invalid/missing objective mode')
                if not re.search(r'^## Original Intent[ \t]*$', text[m.end():], re.M): err('missing Original Intent heading')
            if 'mode' in data and data['mode'] not in ('achievement','maintenance','recurring'): err('invalid mode')
            if data.get('authority','record') not in ('record','explore','advance'): err('invalid authority')
            if 'condition' in data and data['condition'] not in ('unknown','out_of_range','maintained'): err('invalid condition')
            for k in ('importance','urgency'):
                if k in data and (type(data[k]) is not int or not 1 <= data[k] <= 5): err(f'{k} must be integer 1..5 or omitted')
            deps = data.get('requires',[])
            if not isinstance(deps,list) or any(not isinstance(v,str) or not v for v in deps): err('requires must be list of IDs')
            elif len(set(deps)) != len(deps): err('duplicate requires')
        except (OSError, UnicodeError, yaml.YAMLError, ValueError, TypeError) as e: err(str(e))
    # Detect checklist entries directly pointing at Standalone Intent paths.
    for path in [root/'Intent Board.md', *(root/'Intents').rglob('*.md')]:
        if not path.exists(): continue
        fenced = False
        for n, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
            if re.match(r'^\s*(`{3,}|~{3,})', line):
                fenced = not fenced
                continue
            if not fenced and re.match(r'^\s*[-*+]\s+\[[ xX]\]\s+\[\[Intents/', line):
                errors.append(f'{path.relative_to(root)}:{n}: standalone link must not have a checkbox')
    graph = {}
    for uid,(label,data) in records.items():
        deps=data.get('requires',[])
        if not isinstance(deps,list) or any(not isinstance(v,str) for v in deps): continue
        graph[uid] = [x for x in deps if x in records]
        for dep in deps:
            if dep not in records: errors.append(f'{label}: unknown requires ID {dep}')
    done, active = set(), set()
    def visit(uid, trail):
        if uid in active:
            errors.append('dependency cycle: ' + ' -> '.join(trail+[uid])); return
        if uid in done: return
        active.add(uid)
        for dep in graph.get(uid,[]): visit(dep,trail+[uid])
        active.remove(uid); done.add(uid)
    for uid in graph: visit(uid,[])
    return errors, len(records)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    root=parser.parse_args().root.resolve()
    if not (root/'Intents').is_dir(): print('Intents directory missing',file=sys.stderr); return 2
    errors,n=validate(root)
    for e in errors: print(e,file=sys.stderr)
    print(f'{n} independent Intent files; {len(errors)} validation errors')
    return int(bool(errors))

if __name__ == '__main__': raise SystemExit(main())
