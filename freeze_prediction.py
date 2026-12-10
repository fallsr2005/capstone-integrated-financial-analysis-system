"""Ordinary local Git operations, prepared before the student's AI-closed phase.

This script does not generate, read, assess, correct or interpret prediction text.
Run it only after independently writing the prediction, and before the experiment.
"""
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parent
PREDICTION='docs/changed-input-prediction.md'
EXPECTED_REMOTE='https://github.com/fallsr2005/capstone-integrated-financial-analysis-system.git'

def git(*args, capture=True, check=True):
    return subprocess.run(['git',*args],cwd=ROOT,text=True,capture_output=capture,check=check)

def main():
    file=ROOT/PREDICTION
    if not file.is_file() or file.stat().st_size==0:
        raise SystemExit('Write and save your own prediction file first.')
    if git('branch','--show-current').stdout.strip()!='main':
        raise SystemExit('Expected branch main. Stop and inspect the repository before continuing.')
    if git('remote','get-url','origin').stdout.strip()!=EXPECTED_REMOTE:
        raise SystemExit('Unexpected origin; no prediction was pushed.')
    staged=set(git('diff','--cached','--name-only').stdout.splitlines())
    if staged-{PREDICTION}:
        raise SystemExit('Other files are staged. No commit/push was performed; do not mix them with the locked prediction.')
    previous=git('log','-1','--format=%H','--',PREDICTION).stdout.strip()
    if previous:
        changed=git('diff','--quiet','HEAD','--',PREDICTION,check=False)
        if changed.returncode:
            raise SystemExit('A prediction is already committed and now differs. Do not overwrite it after the fact. Preserve the original record.')
    print('Do not use this tool on an empty form. Complete every required section yourself with AI closed.')
    ready=input('If your prediction is complete and you have NOT run the changed case, type FREEZE: ')
    if ready!='FREEZE':
        raise SystemExit('Stopped without a commit or push.')
    if not previous:
        git('add','--',PREDICTION,capture=False)
        git('commit','-m','Preserve my independent pre-run capstone prediction',capture=False)
    git('push','origin','main',capture=False)
    commit=git('log','-1','--format=%H','--',PREDICTION).stdout.strip()
    print('Prediction commit:',commit)
    print('Open this link and verify your unchanged text before execution:')
    print('https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/'+commit+'/'+PREDICTION)
    print('A Git receipt shows preservation order, not proof of independent authorship. Keep AI closed for the run and your own reconciliation.')

if __name__=='__main__':
    try:
        main()
    except subprocess.CalledProcessError:
        raise SystemExit('Git operation failed. Do not run the experiment until the prediction push and GitHub verification succeed.') from None
