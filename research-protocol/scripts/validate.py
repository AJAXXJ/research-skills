#!/usr/bin/env python3
"""Check an issue's handoff files and supplement limits before a stage transition."""
import argparse
import json
from pathlib import Path

BASE = {'state.json', 'handoff.json', 'search_log.md', 'candidates.json', 'literature_summary.md', 'refs.bib'}
GAP = BASE | {'gap_report.md', 'citation_notes.md'}

def validate(root: Path, issue: str, stage: str):
    errors = []
    folder = root / 'reports' / issue
    required = BASE if stage == 'literature' else GAP
    for name in sorted(required):
        if not (folder / name).is_file(): errors.append(f'missing {name}')
    def load(name):
        path = folder / name
        if not path.is_file(): return {}
        try:
            obj = json.loads(path.read_text())
            if not isinstance(obj, dict): raise ValueError('expected object')
            return obj
        except (ValueError, UnicodeDecodeError) as e:
            errors.append(f'invalid {name}: {e}'); return {}
    state, handoff, candidates = map(load, ('state.json','handoff.json','candidates.json'))
    for name, obj in [('state.json',state),('handoff.json',handoff),('candidates.json',candidates)]:
        if not obj: errors.append(f'{name} must be a nonempty object')
    for name, obj in [('state',state),('handoff',handoff),('candidates',candidates)]:
        if obj and obj.get('issue_id') != issue: errors.append(f'{name}.issue_id mismatch')
    for name, obj in [('state',state),('handoff',handoff)]:
        if obj and obj.get('branch') != f'research/{issue}': errors.append(f'{name}.branch mismatch')
    if state:
        rounds, streak = state.get('supplement_round'), state.get('zero_new_streak')
        if type(rounds) is not int or not 0 <= rounds <= 5: errors.append('supplement_round outside 0..5')
        if type(streak) is not int or not 0 <= streak <= 2: errors.append('zero_new_streak outside 0..2')
        supplements = state.get('supplements')
        if not isinstance(supplements, list) or type(rounds) is int and len(supplements) != rounds:
            errors.append('supplements must match supplement_round')
        request_path = folder / 'supplement-request.json'
        if request_path.is_file():
            try:
                request = json.loads(request_path.read_text())
                if not isinstance(request, dict):
                    errors.append('supplement-request.json must be an object')
                    request = {}
                if request.get('status') == 'requested':
                    if type(rounds) is int and rounds >= 5: errors.append('supplement blocked: five-round limit')
                    if type(streak) is int and streak >= 2: errors.append('supplement blocked: two empty rounds')
                    if not request.get('gap_ids') or not request.get('unresolved_questions') or not request.get('suggested_queries') or not request.get('expected_evidence'):
                        errors.append('supplement request lacks target questions, queries, or evidence')
            except (ValueError, UnicodeDecodeError) as e: errors.append(f'invalid supplement-request.json: {e}')
    if handoff:
        expected = 'review' if stage == 'final' else stage
        if handoff.get('stage') != expected: errors.append(f'handoff.stage must be {expected}')
        if not isinstance(handoff.get('artifacts'), list): errors.append('handoff.artifacts must be a list')
        if handoff.get('source_commit') in (None, '', 'pending_commit'):
            errors.append('source_commit must reference a commit')
    if candidates:
        papers = candidates.get('papers')
        if not isinstance(papers, list): errors.append('candidates.papers must be a list')
        else:
            ids = set()
            for i, paper in enumerate(papers):
                if not isinstance(paper, dict): errors.append(f'paper {i} is not an object'); continue
                pid = paper.get('paper_id')
                if not pid or pid in ids: errors.append(f'paper {i} missing or duplicate ID')
                ids.add(pid)
                if paper.get('tier') not in ('must_read','possible','excluded'): errors.append(f'paper {i} invalid tier')
                if not paper.get('reason'): errors.append(f'paper {i} missing screening reason')
    if stage in ('gap','final') and not list((folder/'gaps').glob('G*.md')): errors.append('missing gaps/G*.md')
    index = root/'papers'/'index.json'
    try:
        obj = json.loads(index.read_text())
        if not isinstance(obj.get('papers'),dict) or not isinstance(obj.get('aliases'),dict):
            errors.append('index requires papers and aliases objects')
    except (OSError,ValueError,UnicodeDecodeError) as e: errors.append(f'invalid papers/index.json: {e}')
    return errors

if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('library_root',type=Path);p.add_argument('issue_id');p.add_argument('stage',choices=('literature','gap','final'))
    a=p.parse_args();errors=validate(a.library_root,a.issue_id,a.stage)
    for e in errors: print('ERROR:',e)
    if errors: raise SystemExit(1)
    print(f'OK: {a.issue_id} {a.stage}')
