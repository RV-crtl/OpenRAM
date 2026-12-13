"""Run KiCad 10 native validation on a copy; return evidence even on failure."""
import argparse, hashlib, json, os, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REV='OpenRAM_D4_R09'
parser=argparse.ArgumentParser();parser.add_argument('--kicad-cli');a=parser.parse_args()
opts=[a.kicad_cli,os.environ.get('KICAD_CLI'),shutil.which('kicad-cli'),str(Path(os.environ.get('LOCALAPPDATA',''))/'Programs/KiCad/10.0/bin/kicad-cli.exe'),str(Path(os.environ.get('ProgramFiles','C:/Program Files'))/'KiCad/10.0/bin/kicad-cli.exe')]
cli=next((str(Path(x).resolve()) for x in opts if x and Path(x).is_file()),None)
if not cli:sys.exit('KiCad CLI not found. Set --kicad-cli to the installed KiCad 10 kicad-cli.exe.')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory(prefix='openram_r12_native_') as t:
 t=Path(t);project=t/'project';reports=t/'reports';shutil.copytree(ROOT/'project',project);reports.mkdir()
 sch=project/(REV+'.kicad_sch');pcb=project/(REV+'.kicad_pcb')
 summary={'status':'ENGINEERING HOLD — native evidence only','executable':cli,'steps':{},'source_hashes':{str(p.relative_to(project)):sha(p) for p in sorted(project.rglob('*')) if p.is_file()}}
 def run(name,args):
  try:
   r=subprocess.run([cli,*map(str,args)],capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=600)
   code=r.returncode;stdout=r.stdout;stderr=r.stderr
  except Exception as e:code=-1;stdout='';stderr=repr(e)
  (reports/(name+'.log')).write_text(stdout+'\n--- STDERR ---\n'+stderr,encoding='utf-8');summary['steps'][name]={'exit_code':code,'args':list(map(str,args))};print(name,code,flush=True);return code,stdout
 code,version=run('version',['version']);summary['version']=version.strip()
 if code==0 and version.strip().startswith('10.'):
  run('erc',['sch','erc','--format','json','--severity-all','--exit-code-violations','--output',reports/'erc.json',sch]);run('drc',['pcb','drc','--format','json','--severity-all','--exit-code-violations','--all-track-errors','--schematic-parity','--refill-zones','--save-board','--output',reports/'drc.json',pcb]);run('netlist',['sch','export','netlist','--output',reports/'native.net',sch])
 else:print('KiCad 10 required to match R08; no checks executed.')
 summary['working_board_sha256']=sha(pcb);summary['native_zone_refill_requested']='drc' in summary['steps'];summary['counts']={};clean=False
 try:
  e=json.loads((reports/'erc.json').read_text());d=json.loads((reports/'drc.json').read_text());summary['counts']={'erc':sum(len(s['violations']) for s in e['sheets']),'drc':len(d['violations']),'unconnected':len(d['unconnected_items']),'parity':len(d['schematic_parity'])};clean=all(v==0 for v in summary['counts'].values()) and all(summary['steps'][k]['exit_code']==0 for k in ('erc','drc','netlist'))
 except (KeyError,ValueError,OSError) as e:summary['parse_error']=str(e)
 summary['native_electrical_gate_passed']=clean
 (reports/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
 out=ROOT/'RETURN_OPENRAM_R12.zip'
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for folder in (project,reports):
   for p in sorted(folder.rglob('*')):
    if p.is_file():z.write(p,p.relative_to(t))
 print(json.dumps(summary['counts'],indent=2));print('Return this file:',out);print('Native gate:', 'PASS (fabrication hold remains)' if clean else 'FAIL / INCOMPLETE (expected until routing closes)')
 sys.exit(0 if clean else 1)
