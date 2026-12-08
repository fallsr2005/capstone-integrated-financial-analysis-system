"""Copy only named coursework components; never modify the original projects."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
WORKSPACE = ROOT.parent

def main():
    entries = []
    selections = {
        'target-finance-ai-project': {
            'financial_engine.py': 'reused/corporate/financial_engine.py',
            'valuation_engine.py': 'reused/corporate/valuation_engine.py',
            **{f'data/{name}': f'reused/corporate/data/{name}' for name in (
                'historical-reported.json', 'historical-reconciliation.json',
                'model-inputs-step6.json', 'model-inputs-step7.json',
                'source-fy2024-10k.html', 'source-fy2025-10k.html', 'source-q2-2026-10q.html')},
        },
        'project-2-investment-management': {
            'portfolio_engine.py': 'reused/investment/portfolio_engine.py',
            'data/prices.csv': 'data/prices.csv',
            'data/source-evidence/dgs10-20261120T060822Z.html': 'reused/investment/data/source-evidence/dgs10-20261120T060822Z.html',
        },
    }
    for project, paths in selections.items():
        commit = subprocess.run(['git', '-C', str(WORKSPACE/project), 'rev-parse', 'HEAD'], capture_output=True, text=True)
        for original, destination in paths.items():
            source = WORKSPACE/project/original
            target = ROOT/destination
            target.parent.mkdir(parents=True, exist_ok=True)
            raw = source.read_bytes()
            if target.exists():
                raise RuntimeError(f'Refusing to overwrite existing reused file: {destination}')
            shutil.copyfile(source, target)
            edits = []
            if destination.endswith('/valuation_engine.py'):
                target.write_text(raw.decode('utf-8').replace('from financial_engine import run_analysis', 'from .financial_engine import run_analysis'), encoding='utf-8')
                edits.append('Only import changed to package-relative financial_engine; formulas unchanged.')
            entries.append({'original_project': project, 'original_path': original, 'destination': destination,
                            'original_sha256': hashlib.sha256(raw).hexdigest(),
                            'copied_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
                            'source_commit': commit.stdout.strip() if commit.returncode == 0 else None,
                            'boundary': 'Current local coursework copy; hash proves copying, not original source authenticity.',
                            'capstone_edits': edits})
    for directory in ('reused', 'reused/corporate', 'reused/investment'):
        (ROOT/directory/'__init__.py').write_text('', encoding='utf-8')
    (ROOT/'data/reuse-provenance.json').write_text(json.dumps(entries, indent=2)+'\n', encoding='utf-8')
    print(f'Copied {len(entries)} named files without modifying prior projects.')

if __name__ == '__main__':
    main()
