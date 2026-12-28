import csv
from files import ROOT
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def read(name):
    with (ROOT/'results'/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


dark, light, accent = '#5032B9', '#B7ACEA', '#DD663F'
fig, ax = plt.subplots(figsize=(9,4.5),layout='constrained')
ax.spines[['top','right']].set_visible(False)
ax.set_axisbelow(True)
ax.grid(axis='y',alpha=.16)
rows = [r for r in read('responses.csv') if r['item']=='support']
bars = ax.bar(['Group 0','Group 1'],[float(r['mean'])*100 for r in rows],width=.5,color=[light,dark])
ax.bar_label(bars,fmt='%.1f%%',padding=5)
ax.set_ylabel('Share reporting support (%)')
ax.set_ylim(0,100)
ax.set_title('Support by survey group',loc='left',pad=13,weight='bold',fontsize=15)
fig.savefig(ROOT/'results/overview.png',dpi=145)
