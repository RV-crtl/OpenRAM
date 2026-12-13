"""Transparent production sensitivity, not vendor quotes. All currency AUD ex GST."""
import argparse,json,math

def evaluate(capacity,device_price,pcb,assembly,other,test,pack,setup,quantity,yield_fraction,margin,retail_target):
    if capacity not in (8,16) or quantity<1 or not 0<yield_fraction<=1 or not 0<=margin<1:
        raise ValueError("invalid capacity, quantity, yield or margin")
    vals=(device_price,pcb,assembly,other,test,pack,setup,retail_target)
    if any(not math.isfinite(v) or v<0 for v in vals): raise ValueError("negative/nonfinite inputs")
    if retail_target<=0: raise ValueError("positive retail target required")
    # Conservative: all variable costs including test incurred on failed assemblies;
    # pack only good units. Setup amortized over input starts, then yield-adjusted.
    non_dram=pcb+assembly+other+test+setup/quantity
    per_good=(8*device_price+non_dram)/yield_fraction+pack
    max_cost=retail_target/1.1*(1-margin)
    max_device=(yield_fraction*(max_cost-pack)-non_dram)/8
    return dict(capacity_GiB=capacity,devices=8,cost_good_ex_gst=round(per_good,4),
        cost_per_GiB=round(per_good/capacity,4),retail_required_inc_gst=round(per_good/(1-margin)*1.1,4),
        max_device_price_ex_gst=round(max_device,4),target_feasible=max_device>=0 and device_price<=max_device,
        assumptions={"GST":0.1,"margin":margin,"yield":yield_fraction,"starts":quantity})
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k,t,d in [('capacity',int,16),('device-price',float,10),('pcb',float,12),('assembly',float,8),('other',float,5),('test',float,4),('pack',float,2),('setup',float,500),('quantity',int,1000),('yield-fraction',float,.95),('margin',float,.25),('retail-target',float,149)]:
        p.add_argument('--'+k,type=t,default=d)
    a=p.parse_args();print(json.dumps(evaluate(**vars(a)),indent=2))
