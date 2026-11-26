import argparse,pathlib
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=argparse.ArgumentParser();p.add_argument('directory');a=p.parse_args(); d=pathlib.Path(a.directory)
x=pd.read_csv(d/'measurements.csv'); s=x.groupby(['size_kib','mode','metric']).value.agg(['count','median','mean','std','min','max']).reset_index();s.to_csv(d/'summary.csv',index=False)
for modes,name,y in [(['sequential','random'],'latency','Dependent access time (ns)'),(['bandwidth'],'bandwidth','Logical read throughput (GB/s)')]:
 fig,ax=plt.subplots();
 for m in modes:
  z=s[s['mode']==m]; ax.plot(z.size_kib,z['median'],marker='o',label=m)
 ax.set_xscale('log',base=2);ax.set_xlabel('Working set (KiB)');ax.set_ylabel(y);ax.legend();fig.tight_layout();fig.savefig(d/f'{name}.png',dpi=160);plt.close(fig)
print(s.to_string(index=False))
