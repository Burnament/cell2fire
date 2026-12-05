"""Prepare an idealized, weather-conditioned candidate. Not a historical prediction."""
import argparse
import copy
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil


def change(text,name,value):
    return re.sub(r'(?m)^(\s*'+re.escape(name)+r'\s*=)[^!\n]*',lambda m:m.group(1)+' '+str(value)+', ',text)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--shared',type=Path,required=True);p.add_argument('--candidate',required=True);p.add_argument('--objective',choices=['half','two_thirds','largest','fastest','compute'],required=True);p.add_argument('--variant',type=int,choices=[0,1],required=True);a=p.parse_args()
    root=Path(__file__).resolve().parents[1];engine=root/'.local/engine';shared=json.loads(a.shared.read_text())
    if shared['metadata']['vs']['units'] not in ('m/s','m s-1'):raise ValueError('Confirm wind-speed units before conversion')
    candidate=engine/'burnament-search'/a.candidate
    if candidate.exists():raise FileExistsError('Preserve candidate inputs')
    candidate.mkdir(parents=True);base=json.loads((root/'config/native-case.json').read_text());case=copy.deepcopy(base)
    case['scenario_id']='explore-'+a.objective+'-'+str(a.variant);case['purpose']='native-smoke'
    weather_index=0 if a.objective=='compute' else a.variant
    wind=shared['values']['vs'][weather_index if a.objective in ('half','compute') else a.variant+1]
    moisture=6. if a.objective=='compute' else ([6.,10.][a.variant] if a.objective=='half' else [3.,6.][a.variant])
    relative='burnament-search/'+a.candidate
    # Native conventions and sampling decisions are documented in docs/optimization.md.
    source=engine/'data/Sub40x40';inputs=candidate/'Inputs';shutil.copytree(source,inputs)
    with (inputs/'Weather.csv').open(newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
    for row in rows:row['WS']=str(wind*3.6);row['TMP']=str(shared['values']['tmmx'][weather_index]-273.15);row['RH']=str(shared['values']['rmin'][weather_index])
    with (inputs/'Weather.csv').open('w',newline='') as f:writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)
    args=case['argv'];args[args.index('--input-instance-folder')+1]='{engine_root}/'+relative+'/Inputs/'
    # Bounded calibration multipliers, not a change to the FBP equations.
    for flag in ['--HFactor','--FFactor','--BFactor','--EFactor']:
        factor=[.75,1.25][a.variant] if a.objective in ('largest','fastest') else 1.
        if a.objective=='two_thirds' and flag=='--HFactor':factor=[1.5,2.][a.variant]
        args[args.index(flag)+1]=str(factor)
    case['datasets'][0]['files']=[relative+'/Inputs/'+Path(f).name for f in case['datasets'][0]['files']]
    case['parameter_inventory']['coverage']='declared-only; not a complete effective inventory'
    case['data_coverage']='declared-only'
    receipt=candidate/'commons-input-receipt.json';receipt.write_text(json.dumps(shared['receipt'],indent=2)+'\n')
    case['datasets'].append(dict(dataset_id='gridmet-exploration-weather',version='2020-08-14-to-16',role='model-input',files=[relative+'/commons-input-receipt.json']))
    case['exploration']=dict(objective=a.objective,variant=a.variant,wind_m_s=wind,moisture_percent=moisture,shared_input_sha256=hashlib.sha256(a.shared.read_bytes()).hexdigest(),officially_rankable=False)
    (candidate/'case.json').write_text(json.dumps(case,indent=2)+'\n');print(candidate/'case.json')


if __name__=='__main__':main()
