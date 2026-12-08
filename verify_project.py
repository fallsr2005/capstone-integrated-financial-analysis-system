"""Record real developer checks; never mark student-owned evidence complete."""
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import zipfile

ROOT=Path(__file__).resolve().parent

def redact(text):
    return text.replace(str(ROOT),'<capstone>').replace(str(Path.home()),'<user>')

def main():
    started=time.monotonic()
    result=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],cwd=ROOT,capture_output=True,text=True)
    log=redact(result.stdout+'\n'+result.stderr)
    match=re.search(r'Ran (\d+) tests?',log)
    if result.returncode or not match or '\nOK' not in log:
        print(log)
        raise SystemExit('Verification failed; no passing record written.')
    skipped=re.findall(r'skipped',log)
    if skipped:
        raise SystemExit('Skipped checks require a qualified record; full pass not claimed.')
    record={'executed_at_utc':datetime.now(timezone.utc).isoformat(), 'kind':'actual developer verification, not independent student/cold review',
            'python':sys.version.split()[0], 'test_command':'python -m unittest discover -s tests -v',
            'tests_run':int(match[1]),'exit_code':result.returncode,'elapsed_seconds':round(time.monotonic()-started,3),
            'test_log':log,'initial_environment_failure':'Sandboxed venv creation failed at ensurepip. Approved isolated setup succeeded.',
            'initial_test_cleanup_failure':'Earlier sandboxed UI tests passed assertions but temporary-file cleanup raised a permission error; rerun with approved permissions to verify clean completion.',
            'independent_reviewer':'PENDING: not represented by this developer run.'}
    freeze=subprocess.check_output([sys.executable,'-m','pip','freeze'],cwd=ROOT,text=True)
    record['installed_packages']=freeze.splitlines()
    record['actual_ai_evidence']='PENDING: no Purdue key/model configured; no successful call claimed.'
    (ROOT/'outputs').mkdir(exist_ok=True)
    (ROOT/'outputs/developer-verification.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print(f"Actual verification: {record['tests_run']} tests passed, no skips; {record['elapsed_seconds']} seconds.")
    print('Launch-post words:',len((ROOT/'docs/launch-post.md').read_text(encoding='utf-8').split()))
    # Reproduce actual output with the same isolated Python environment.
    subprocess.run([sys.executable,'capstone_engine.py'],cwd=ROOT,check=True)

if __name__=='__main__':
    main()
