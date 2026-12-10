"""Run only during the student's AI-closed exercise after their own precommit.

This tool records execution, not authorship. It never writes a prediction or diagnosis.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
from capstone_engine import run_case

ROOT = Path(__file__).resolve().parent

def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()

def prediction_matches_commit(working_bytes, committed_bytes):
    """Allow only Windows/Git line-ending representation differences, not edits."""
    return working_bytes.replace(b'\r\n',b'\n') == committed_bytes.replace(b'\r\n',b'\n')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--control',required=True,choices=['price','operating_margin_shift_pp','annual_cost','minimum_sgov'])
    parser.add_argument('--value',required=True,type=float)
    parser.add_argument('--prediction',default='docs/changed-input-prediction.md')
    args=parser.parse_args()
    prediction=(ROOT/args.prediction).resolve()
    if ROOT not in prediction.parents or not prediction.is_file():
        raise SystemExit('A student-authored prediction file inside the repository is required.')
    relative=prediction.relative_to(ROOT).as_posix()
    raw=prediction.read_bytes()
    try:
        committed=subprocess.check_output(['git','show','HEAD:'+relative],cwd=ROOT,stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        raise SystemExit('Prediction is not committed. Commit, push and verify it on GitHub before running.') from None
    if not prediction_matches_commit(raw,committed):
        raise SystemExit('Prediction differs from the commit. Do not run until your original prediction is committed and pushed.')
    precommit=git('log','-1','--format=%H','--',relative)
    if subprocess.run(['git','merge-base','--is-ancestor',precommit,'origin/main'],cwd=ROOT,capture_output=True).returncode:
        raise SystemExit('Prediction commit is not present in local origin/main tracking history. Push it and verify it on GitHub before the run.')
    if not prediction.read_text(encoding='utf-8').strip():
        raise SystemExit('Prediction is empty.')
    old={'price':153.29,'operating_margin_shift_pp':0.,'annual_cost':0.,'minimum_sgov':.10}[args.control]
    if args.value==old:
        raise SystemExit('Choose a genuinely changed material input.')
    before=run_case()
    after=run_case(**{args.control:args.value})
    restored=run_case()
    record={'run_at_utc':datetime.now(timezone.utc).isoformat(),'code_commit':git('rev-parse','HEAD'),
            'prediction_path':relative,'prediction_commit':precommit,'prediction_sha256':hashlib.sha256(raw).hexdigest(),
            'committed_prediction_sha256':hashlib.sha256(committed).hexdigest(),
            'prediction_comparison':'Exact content equality after CRLF-to-LF normalization only; no wording/spacing edits allowed.',
            'control':args.control,'old_value':old,'new_value':args.value,
            'units':{'price':'USD per share','operating_margin_shift_pp':'percentage points','annual_cost':'annual decimal','minimum_sgov':'fraction of NAV'}[args.control],
            'before':before,'after':after,'restored':restored,
            'restoration_matches_base':before['snapshot_id']==restored['snapshot_id'],
            'authorship_boundary':'Execution tool does not prove AI-off authorship or independent performance; student must preserve truthful evidence.',
            'student_reconciliation':'Not generated: student must independently supply prediction-versus-actual explanation and decision effect.'}
    folder=ROOT/'outputs/student-experiment';folder.mkdir(exist_ok=True,parents=True)
    output=folder/(datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.json')
    with output.open('x',encoding='utf-8') as f:
        json.dump(record,f,indent=2,allow_nan=False);f.write('\n')
    print('Preserved actual before, after and restored numeric outputs:',output.relative_to(ROOT))
    print('Restoration matches:',record['restoration_matches_base'])
    print('Write your own reconciliation and actual decision effect with AI closed.')

if __name__=='__main__':
    main()
