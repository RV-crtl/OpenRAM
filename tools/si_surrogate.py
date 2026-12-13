"""Independent sensitivity surrogate, NOT IBIS, NOT eye/BER qualification.
Run python tools/si_surrogate.py route_screen.json > surrogate.json.
Lossy uniform single-ended equivalent transmission line plus RLC load.
The geometric screen is compensated length, not extracted electrical length.
"""
import cmath, math, itertools, json, sys
C0=299792458
def mul(a,b):
    return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def transfer(f, length_mm, er, tand, z0, rs, rt, cp, lp, rp):
    w=2*math.pi*f
    beta=w*math.sqrt(er)/C0
    gamma=complex(beta*tand/2,beta)
    t=gamma*length_mm/1000
    tl=(cmath.cosh(t),z0*cmath.sinh(t),cmath.sinh(t)/z0,cmath.cosh(t))
    a,b,c,d=mul(tl,(1,rp+1j*w*lp*1e-9,0,1))
    y=1/rt+1j*w*cp*1e-12
    return 1/(a+b*y+rs*(c+d*y))
def main(route):
    assert len(route['data'])==88
    # 4 sample frequencies. Source + 15 ohm external series; receiver ODT and lumped package.
    corners=list(itertools.product((3.6,4.1,4.6),(.012,.025),(40,50,60),(34,48),(40,60,120,240),(.5,2),(.25,2),(.1,1)))
    rows=[]
    for p in route['data']:
        if p['n'].startswith('DQS'):continue
        L=p['len']; values=[]
        for f in (0.8e9,1.6e9,3.2e9,4.8e9):
            mags=[20*math.log10(abs(transfer(f,L,e,t,z,r+15,rt,c,l,rr))) for e,t,z,r,rt,c,l,rr in corners]
            values.append({'frequency_hz':f,'min_db':min(mags),'max_db':max(mags)})
        rows.append({'signal':p['n'],'geometry_length_mm':L,'delay_ps_assumed_er_range':[L*1e9*math.sqrt(3.6)/C0,L*1e9*math.sqrt(4.6)/C0],'voltage_transfer_db':values})
    # Analytic DC limit / zero-length ideal matched divider regression.
    assert abs(transfer(0,0,4.1,.02,50,50,50,0,0,0)-.5)<1e-12
    return {'status':'sensitivity only; no pass/eye/BER claim','corner_count':len(corners),'paths':len(rows),'method':'uniform-line approximation, no connector, package coupling, source waveform, nonlinear clamps or host model; use to compare sensitivities only','rows':rows}
if __name__=='__main__':print(json.dumps(main(json.load(open(sys.argv[1]))),indent=2))
