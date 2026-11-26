import argparse, csv, pathlib, subprocess, platform, random, datetime, json
ROOT=pathlib.Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser(); p.add_argument('--sizes',nargs='+',type=int,default=[16,64,256,1024,4096,16384,65536]); p.add_argument('--trials',type=int,default=5); p.add_argument('--output',default='results/local'); a=p.parse_args()
 if a.trials<1 or any(s<1 or s>262144 for s in a.sizes): p.error('invalid trials or sizes')
 out=ROOT/a.output; out.mkdir(parents=True,exist_ok=True); build=ROOT/'build'; build.mkdir(exist_ok=True)
 for name in ['memory','bandwidth']: subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'benchmarks'/f'{name}.cpp'),'-o',str(build/name)],check=True)
 meta={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'platform':platform.platform(),'compiler':subprocess.check_output(['g++','--version'],text=True),'sizes_kib':a.sizes,'trials':a.trials,'cpu':pathlib.Path('/proc/cpuinfo').read_text().split('\n\n')[0],'meminfo':pathlib.Path('/proc/meminfo').read_text(),'environment':'Linux; virtualization and shared-host effects may apply'}
 (out/'environment.json').write_text(json.dumps(meta,indent=2))
 jobs=[(s,t,m) for s in a.sizes for t in range(a.trials) for m in ['sequential','random','bandwidth']]; random.Random(42).shuffle(jobs)
 with (out/'measurements.csv').open('w',newline='') as f:
  w=csv.writer(f); w.writerow(['size_kib','trial','mode','metric','value'])
  for s,t,m in jobs:
   cmd=[str(build/('bandwidth' if m=='bandwidth' else 'memory')),str(s)]
   if m!='bandwidth':cmd += [m,str(1000+t)]
   value=float(subprocess.check_output(cmd,text=True).split(',')[0]); w.writerow([s,t,m,'GB/s' if m=='bandwidth' else 'ns/access',value]); f.flush()
if __name__=='__main__':main()
