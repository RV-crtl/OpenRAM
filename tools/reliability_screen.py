"""OpenRAM R36 component stress sensitivity. Not a life prediction or electrical qualification."""
import csv,json,pathlib,math
ROOT=pathlib.Path(__file__).resolve().parents[1]
def rating(p,t):
    return p*max(0.,min(1.,(155-t)/85))
def run():
    rows=list(csv.DictReader((ROOT/'BOM.csv').open()))
    alert=next(r for r in rows if r['references']=='R126')
    assert alert['value']=='47R' and alert['footprint']=='OpenRAM:R0402V'
    assert alert['primary_mpn']=='ERJ-PA2F47R0X'
    power=1.26**2/(47*.99)
    data=[]
    for t in [45,70,85,95,105,125]:
        data.append(dict(ambient_C=t,stress_mW=power*1000,old_rating_mW=rating(.063,t)*1000,new_rating_mW=rating(.2,t)*1000,old_load_fraction=power/rating(.063,t),new_load_fraction=power/rating(.2,t)))
    # 8Gb 8-chip and 16Gb 8-chip configurations, IDD7/IPP7 x8 DDR4-3200,
    # sourced from Alliance Rev1.0 Table154 and Rev1.1 Table146, TC <=85 C.
    drams=[]
    for density,idd in [(8,155),(16,167)]:
        vdd=8*idd/1000; vpp=8*8/1000
        drams.append(dict(module_GB=density,VDD_A=vdd,VPP_A=vpp,nominal_rail_W=1.2*vdd+2.5*vpp,upper_voltage_rail_W=1.26*vdd+2.75*vpp))
    assert abs(data[3]['new_load_fraction']-.24168278529980658)<1e-9
    return dict(status='sensitivity only; no lifetime/qualification claim',alert_R126=dict(assumed_VDD_max=1.26,R_min=47*.99,full_drop_current_mA=1.26/(47*.99)*1000,full_drop_power_mW=power*1000,derating=data),DRAM_IDD7_scenario=drams,limitations=['resistor ambient/terminal heat transfer must be validated against vendor conditions','ALERT sink capability and resistor value/topology not validated','DRAM rail figures are standardized test scenarios not absolute module power limits; host VTT, VDDSPD, termination, I/O and transient currents excluded','capacitor effective C, fatigue, contact wear and thermal environment unmeasured'])
if __name__=='__main__':print(json.dumps(run(),indent=2))
