"""
stork_project2_analytics.py
Logistics Analytics Portfolio -- HS Classification & Duty Analysis
Employer: Stork Logistics Canada
Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
SEED=1423; CHAPTERS=['Ch.84', 'Ch.85', 'Ch.87', 'Ch.73', 'Ch.39', 'Ch.90', 'Ch.94', 'Ch.48']; VOLUMES=[2200, 1960, 1580, 900, 660, 410, 270, 110]; MFN_RATES=[5.5, 6.5, 6.5, 6.5, 6.5, 6.5, 6.5, 0.0]
LGREY="#F5F5F5"; NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; SLATE="#546E7A"
rng=np.random.default_rng(SEED); n=len(CHAPTERS)
vols=np.array(VOLUMES,dtype=float)+rng.normal(0,30,n); vols=np.clip(vols,50,3000).astype(int)
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4),facecolor=LGREY)
cl=[NAVY,TEAL,AMBER,RED,SLATE,"#4CAF50","#9C27B0","#FF5722"][:n]
ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.barh(CHAPTERS[::-1],vols[::-1],color=cl[::-1],alpha=0.82)
ax1.set_xlabel("Shipment Volume"); ax1.set_title("HS Chapter Volume Distribution",color=NAVY,fontsize=10,fontweight="bold")
ax2.bar(CHAPTERS,MFN_RATES,color=[TEAL if r>0 else SLATE for r in MFN_RATES],alpha=0.82)
ax2.set_ylabel("MFN Duty Rate (%)"); ax2.set_ylim(0,9); ax2.tick_params(axis="x",labelsize=7)
ax2.set_title("MFN Duty Rates by HS Chapter",color=NAVY,fontsize=10,fontweight="bold")
fig.suptitle(f"HS Classification & Duty Analysis -- Total: {int(np.sum(vols)):,} Shipments",color=NAVY,fontsize=12,fontweight="bold")
plt.tight_layout()
fig.savefig("stork_project2_chart.png",dpi=150,bbox_inches="tight",facecolor=LGREY); plt.close(fig)
print(f"Top: {CHAPTERS[0]} ({vols[0]:,}) | Total: {int(np.sum(vols)):,}")
print("Chart saved: stork_project2_chart.png")
