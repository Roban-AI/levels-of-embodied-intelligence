#!/usr/bin/env python3
"""Render every reviewed registry row; prospective annotations have a separate panel."""
import csv,hashlib,json,os
from pathlib import Path
os.environ.setdefault('SOURCE_DATE_EPOCH','1793001600')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]; f=R/'data/systems.csv'
rows=list(csv.DictReader(f.open()))
groups=[('L0 / L1 / L1.5',{'0','1','1.5'}),('L2 · frozen generalists',{'2'}),('L2.5 · candidate evidence',{'2.5'}),('Provisional / prospective',{'3†','3p'}),('Components',{'n/a'})]
fig,axes=plt.subplots(1,5,figsize=(17,13)); texts=[]
for ax,(title,levels) in zip(axes,groups):
 ax.axis('off');group=[r for r in rows if r['level'] in levels]
 ax.set_title(f'{title} ({len(group)})',fontsize=10,color='#4F6D8F',pad=14)
 for i,row in enumerate(group):
  label=row['name']
  if row['level'] in {'3†','3p','1.5'}:label+=' ['+row['level']+']'
  texts.append(ax.text(0,1-i/47,label,fontsize=8,va='top',transform=ax.transAxes))
fig.suptitle(f"Levels of Embodied Intelligence · {sum(r['level']!='n/a' for r in rows)} agent systems + {sum(r['level']=='n/a' for r in rows)} components",fontsize=16,y=.98)
fig.text(.03,.025,'3†: provisional, not full certification. 3p: mechanism direction, not an attained level. No full L3 pass in the audited pool.',fontsize=10)
fig.subplots_adjust(top=.93,bottom=.07,left=.03,right=.99,wspace=.20)
fig.canvas.draw(); boxes=[t.get_window_extent(fig.canvas.get_renderer()) for t in texts]
assert not any(a.overlaps(b) for i,a in enumerate(boxes) for b in boxes[i+1:]),'Text overlap'
out=R/'figures';out.mkdir(exist_ok=True)
for ext in ['png','pdf']:fig.savefig(out/f'levels_matrix.{ext}',dpi=160)
(out/'levels_manifest.json').write_text(json.dumps({'systems_csv_sha256':hashlib.sha256(f.read_bytes()).hexdigest()},indent=2)+'\n')
print('Rendered all',len(rows),'rows; collision check passed')
