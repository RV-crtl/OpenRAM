"""Engineering release preflight; evidence presence is not engineering signoff."""
import argparse, csv, hashlib, json, pathlib, sys, re
from native_gate import gate
parser=argparse.ArgumentParser();parser.add_argument('--stage',choices=['prototype','production'],default='prototype');stage=parser.parse_args().stage
root=pathlib.Path(__file__).resolve().parents[1]; errors=[]; board=None
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
try:
    board=next((root/'project').glob('*.kicad_pcb')); text=board.read_text()
    if not re.search(r'\(stackup\s',text): errors.append('Explicit stack-up absent')
    if (root/'engineering/R34_reference_stack.json').exists(): errors.append('R34 reference stack-up provisional; manufacturer-approved replacement and validation required')
    report=gate(root/'project',root/'reports')
    if not report.get('native_electrical_pass'): errors.append('Native electrical gate not passed')
    hashes=(root/'reports/source-hashes.txt').read_text().splitlines()
    for p in (root/'project').glob('*.kicad_*'):
        if p.suffix in ('.kicad_pcb','.kicad_sch','.kicad_pro') and not any(x.split()[0]==sha(p) and x.split()[-1]=='project/'+p.name for x in hashes): errors.append('Native source hash missing/mismatch: '+p.name)
except (OSError,ValueError,StopIteration,KeyError) as ex: errors.append('Native/stackup evidence incomplete: '+str(ex))
with (root/'BOM.csv').open(newline='') as f:
    for row in csv.DictReader(f):
        if not row['procure'].startswith('NO (integrated)') and row['procure']!='APPROVED': errors.append('Unqualified procurement: '+row['references'])
required=['pinmap','stackup_impedance','timing_si','power_integrity','mechanical_dfm','spd','ignored_checks_review','bom_availability','independent_review']+(['prototype_qualification'] if stage=='production' else [])
evidence=json.loads((root/'release_evidence.json').read_text())
for key in required:
    e=evidence.get(key,{})
    p=(root/e.get('path','')).resolve()
    if not e.get('approved') or not p.is_relative_to(root) or not p.is_file() or sha(p)!=e.get('sha256') or (board is None or e.get('board_sha256')!=sha(board)): errors.append('Missing revision-specific approval: '+key)
print(json.dumps({'stage':stage,'release_preflight_pass':not errors,'requires_independent_engineer_signoff':True,'errors':errors},indent=2))
sys.exit(bool(errors))
