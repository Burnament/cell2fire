"""Reproduce v2/v3 fixed-horizon refinements from a prepared v0 seed; no official ranking."""
import argparse
from pathlib import Path
import json,shutil,struct


def main():
    root=Path(__file__).resolve().parents[1]
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--objective',choices=['half','two_thirds','largest','fastest'],required=True);p.add_argument('--variant',type=int,choices=[2,3,4,5,6,7],required=True);a=p.parse_args();objective,variant=a.objective,a.variant
    if variant>3 and objective!='two_thirds':p.error('Adaptive variants 4–7 apply only to the two-thirds objective')
    engine=root/'.local/engine-traced'
    seed='half-v0' if objective in ('half','largest','fastest') else 'two_thirds-v0'
    previous=engine/'burnament-search'/seed;target=engine/'burnament-search'/f'{objective}-v{variant}'
    if target.exists():raise FileExistsError('Preserve prior candidates')
    shutil.copytree(previous,target);case=json.loads((previous/'case.json').read_text());old='burnament-search/'+seed;new='burnament-search/'+target.name
    case=json.loads(json.dumps(case).replace(old,new));case['scenario_id']='explore-'+target.name;case['exploration'].update(objective=objective,variant=variant)
    args=case['argv']
    if objective=='two_thirds':args[args.index('--HFactor')+1]=str({2:1.25,3:1.4,4:1.3,5:1.325,6:1.35,7:1.375}[variant])
    elif objective=='half':
     for flag in ['--HFactor','--FFactor','--BFactor','--EFactor']:args[args.index(flag)+1]=str([.75,1.25][variant-2])
    else:
     for flag in ['--HFactor','--FFactor','--BFactor','--EFactor']:args[args.index(flag)+1]=str([1.5,2.][variant-2])
    # These refinements retain the same observed weather and initial fuel sample as their seed.
    (target/'case.json').write_text(json.dumps(case,indent=2)+'\n')


if __name__=='__main__':main()
