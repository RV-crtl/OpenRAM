"""Fail closed on absent native evidence, nonzero KiCad commands, or any reported finding."""
import argparse,json,pathlib,sys,csv,re

def gate(project,reports):
    p=pathlib.Path(project); r=pathlib.Path(reports)
    errs=[]
    try:
        board=list(p.glob('*.kicad_pcb')); sch=list(p.glob('*.kicad_sch'))
        assert len(board)==len(sch)==1,'expected exactly one board/schematic pair'
        version=(r/'version.log').read_text().strip(); assert version.startswith('10.'),'KiCad 10 required'
        for name in ('erc','drc','netlist'):
            if int((r/(name+'.exit')).read_text())!=0:errs.append(name+' CLI reported failure')
        e=json.loads((r/'erc.json').read_text()); d=json.loads((r/'drc.json').read_text())
        counts={'erc':sum(len(s['violations']) for s in e['sheets']), 'drc':len(d['violations']), 'unconnected':len(d['unconnected_items']), 'parity':len(d['schematic_parity'])}
        errs.extend(k+'='+str(v) for k,v in counts.items() if v)
        ignored={'erc':e['ignored_checks'],'drc':d['ignored_checks']}
        if any(ignored.values()):errs.append('Ignored native checks are not permitted for this revision')
        assert (r/'native.net').stat().st_size>0,'missing exported native netlist'
        return {'native_electrical_pass':not errs,'counts':counts,'ignored_checks':ignored,'errors':errs,'fabrication_ready':False}
    except (OSError,ValueError,KeyError,AssertionError,TypeError) as ex:
        return {'native_electrical_pass':False,'errors':errs+[str(ex)],'fabrication_ready':False}
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('project');a.add_argument('reports');z=a.parse_args()
    out=gate(z.project,z.reports); print(json.dumps(out,indent=2)); pathlib.Path(z.reports).mkdir(parents=True,exist_ok=True); (pathlib.Path(z.reports)/'gate.json').write_text(json.dumps(out,indent=2));sys.exit(0 if out['native_electrical_pass'] else 1)
