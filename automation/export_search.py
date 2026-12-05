"""Export native exploration geometry without claiming tournament eligibility."""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import re
import numpy as np
import rasterio
from rasterio.transform import from_origin


def main():
    root=Path(__file__).resolve().parents[1];p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    module=root.parent/'administration-/automation/probe_geometry.py';spec=importlib.util.spec_from_file_location('geometry_export',module);g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
    run=a.run.resolve();candidate=run.name;limitations=['Weather-conditioned idealized/sample case; not a historical reconstruction.','Effective parameter/data inventories and scientific review remain incomplete.']
    trace=run/'arrival-trace.csv'
    if not trace.exists():raise ValueError('Successful-ignition trace required; grid numbers are not a simulation clock')
    forest=root/'.local/engine/data/Sub40x40/Forest.asc'
    with forest.open() as f:header=dict(f.readline().split() for _ in range(6))
    rows,cols=int(header['nrows']),int(header['ncols']);cell=float(header['cellsize']);transform=from_origin(float(header['xllcorner']),float(header['yllcorner'])+rows*cell,cell,cell)
    arrival=np.full((rows,cols),np.inf);arrival.flat[970-1]=0
    with trace.open() as f:
        for year,target,time in csv.reader(f):
            if int(year)!=1:raise ValueError('One-year exploration only')
            i=int(target)-1;arrival.flat[i]=min(arrival.flat[i],float(time))
    final=np.loadtxt(sorted((run/'Grids/Grids1').glob('ForestGrid*.csv'))[-1],delimiter=',')==1
    if not np.array_equal(np.isfinite(arrival),final):raise ValueError('Arrival trace does not reproduce final burned grid')
    times=list(range(0,21601,1800));masks=[arrival<=t for t in times];sources=[trace]
    crs=dict(kind='local-cartesian',units='metre',not_georeferenced=True)
    limitations+=['One 100 m initial cell exceeds the proposed 900 m² cap.','Clock records end-of-step successful ignition; initial declared cell 970 is t=0.','Native CRS identity remains unverified; no EPSG code is invented.']
    g.export(masks,times,transform,crs,run,a.output,root.name,candidate,sources,limitations)


if __name__=='__main__':main()
