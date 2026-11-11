"""Reproduce the archived analysis offline without changing reference results."""
import hashlib
import json
import runpy
import shutil
import sys
import tempfile
import types
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def load(path):
    path = Path(path)
    if path.suffix == '.jsonl':
        return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]
    return json.loads(path.read_text())


def compare(expected, actual):
    if isinstance(expected, dict):
        assert expected.keys() == actual.keys()
        for key in expected:
            compare(expected[key], actual[key])
    elif isinstance(expected, list):
        assert len(expected) == len(actual)
        for a, b in zip(expected, actual):
            compare(a, b)
    elif isinstance(expected, (float, int)) and not isinstance(expected, bool):
        assert np.isclose(expected, actual, rtol=1e-10, atol=1e-12), (expected, actual)
    else:
        assert expected == actual, (expected, actual)


def main():
    for name, digest in load(ROOT / 'provenance/PUBLICATION_MANIFEST.json').items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    assignments = load(ROOT / 'requests/assignments_1800.jsonl')
    assert len(assignments) == len({a['custom_id'] for a in assignments}) == 1800
    raw = []
    for model in ['gpt', 'claude']:
        for wave in range(1, 4):
            rows = load(ROOT / f'raw_responses/{model}_wave_{wave:02d}.jsonl')
            assert len(rows) == 300
            raw.extend(rows)
    assert len({r['custom_id'] for r in raw}) == 1800
    assert {r['custom_id'] for r in raw} == {a['custom_id'] for a in assignments}
    original = load(ROOT / 'provenance/recovery/original_batch_results.jsonl')
    retried = load(ROOT / 'provenance/recovery/retry_batch_results.jsonl')
    canceled = {r['custom_id'] for r in original if r['result']['type'] == 'canceled'}
    assert len(canceled) == 11
    assert {r['custom_id'] for r in retried} == canceled
    originals = {r['custom_id']: r for r in load(ROOT / 'requests/claude_wave_01.json')['requests']}
    retry_requests = load(ROOT / 'provenance/recovery/missing_requests_exact.json')['requests']
    assert {r['custom_id'] for r in retry_requests} == canceled
    assert all(r == originals[r['custom_id']] for r in retry_requests)
    recovered = {r['custom_id']: r for r in original if r['result']['type'] == 'succeeded'}
    recovered.update({r['custom_id']: r for r in retried})
    assert len(recovered) == 300
    assert recovered == {r['custom_id']: r for r in load(ROOT / 'raw_responses/claude_wave_01.jsonl')}

    with tempfile.TemporaryDirectory(prefix='wording-reproduction-') as directory:
        work = Path(directory)
        for name in ['requests', 'raw_responses']:
            shutil.copytree(ROOT / name, work / name)
        (work / 'results').mkdir()
        (work / 'scripts').mkdir()
        shutil.copyfile(ROOT / 'analysis/archived/analyze.py', work / 'scripts/analyze.py')
        # Supply only portable paths and I/O helpers to the unchanged archived script.
        shim = types.ModuleType('prepare')
        shim.P = work
        shim.SOURCE = ROOT
        shim.load = load
        def save(name, obj):
            (work / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
        shim.save = save
        shim.lines = lambda name, rows: (work / name).write_text(''.join(json.dumps(r) + '\n' for r in rows))
        sys.modules['prepare'] = shim
        sys.argv = [str(work / 'scripts/analyze.py')]
        runpy.run_path(sys.argv[0], run_name='__main__')
        for name in ['contrasts.json', 'condition_rates_and_quality.json', 'technical_quality.json']:
            compare(load(ROOT / 'results' / name), load(work / 'results' / name))
        for name in ['scored_new.csv', 'leave_one_scenario_out.csv']:
            pd.testing.assert_frame_equal(pd.read_csv(ROOT / 'results' / name), pd.read_csv(work / 'results' / name), check_exact=False, rtol=1e-10, atol=1e-12)
        df = pd.read_csv(work / 'results/scored_new.csv')
        assert df.selection_readable.sum() == 1799
        assert df.hard_constraint_violation.sum() == 0
        assert df.loc[df.selection_readable == 0, 'custom_id'].tolist() == ['wording_claude_CON_SFT_021_high_r04_C']
        print('VERIFIED: 1,800 envelopes; 1,799 readable choices; exact recovery and retry objects; all 72 contrasts, rates, scores and influence diagnostics match archived results.')


if __name__ == '__main__':
    main()
