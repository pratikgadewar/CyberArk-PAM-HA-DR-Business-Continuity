"""Render the conceptual diagram; matplotlib required only for this file."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(14, 8.2), dpi=150)
fig.patch.set_facecolor('#F4F7FA')
ax.set_facecolor('#F4F7FA')
ax.set_xlim(0, 14)
ax.set_ylim(0, 8.2)
ax.axis('off')
navy='#153D52'; teal='#176A70'; grey='#5B7181'; amber='#986B30'
def box(x,y,w,h,title,body,fc='#FFFFFF',ec='#B6CCD6',tc=navy):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.03,rounding_size=0.14',fc=fc,ec=ec,lw=1.4))
    ax.text(x+.2,y+h-.32,title,fontsize=12.3,fontweight='bold',color=tc,va='top')
    ax.text(x+.2,y+h-.83,body,fontsize=9.6,color=tc,va='top',linespacing=1.45)
def arrow(x1,y1,x2,y2,color=grey,ls='-',rad=0):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=13,lw=1.5,color=color,linestyle=ls,connectionstyle=f'arc3,rad={rad}',shrinkA=0,shrinkB=0))
ax.text(.45,7.82,'CyberArk PAM | Recovery assurance',fontsize=23,color=navy,fontweight='bold',va='top')
ax.text(.47,7.30,'Conceptual failure domains and evidence flow · independent reference',fontsize=11.2,color=grey,va='top')
box(.5,5.07,4.7,1.65,'PRIMARY SERVICE DOMAIN','Vault data service\nPVWA · CPM · PSM · CP/CCP',fc='#FFFFFF')
box(8.8,5.07,4.7,1.65,'RECOVERY DOMAIN','Recovery data copy\nApproved service restoration approach',fc='#FFFFFF')
arrow(5.2,6.0,8.8,6.0,teal)
ax.text(7,6.22,'Recovery data evidence',fontsize=9.5,ha='center',color=teal,fontweight='bold')
ax.text(7,5.72,'Topology and method depend\non installed release',fontsize=8.6,ha='center',va='top',color=grey)
box(.5,2.8,4.7,1.52,'RPO | Recovery-point age','Outage minus accepted recovery point\nIntegrity reviewed before assessment',fc='#E6F1F1',ec='#9DC4C2',tc=teal)
box(8.8,2.8,4.7,1.52,'RTO | Service restoration','Outage until accepted business recovery\nPAM workflows and controls verified',fc='#E6F1F1',ec='#9DC4C2',tc=teal)
arrow(2.85,5.07,2.85,4.32)
arrow(11.15,5.07,11.15,4.32)
box(5.45,2.8,3.1,1.52,'10 EVIDENCE GATES','Authority · writer isolation\nIntegrity · controls · acceptance',fc='#FFF4E6',ec='#DBB47E',tc=amber)
arrow(5.2,3.53,5.45,3.53,teal)
arrow(8.8,3.53,8.55,3.53,teal)
arrow(7,2.8,7,2.22,amber)
box(.5,.45,6.45,1.45,'REVIEW_READY','All gates PASS and both objectives MET.\nHuman review only — no recovery authorization.',fc='#153D52',ec='#153D52',tc='#FFFFFF')
box(7.28,.45,6.22,1.45,'HOLD','Any failed or pending gate, unknown objective\nor objective breach requires review.',fc='#FFF4E6',ec='#DBB47E',tc=amber)
arrow(7,2.22,3.7,1.90,teal)
arrow(7,2.22,10.4,1.90,amber)
ax.text(.5,.12,'Logical illustration · no live connectivity, infrastructure changes or vendor-approved execution sequence',fontsize=8.3,color=grey)
fig.subplots_adjust(left=0,right=1,bottom=0,top=1)
fig.savefig(Path(__file__).with_name('recovery-reference.png'),facecolor=fig.get_facecolor(),bbox_inches=None)
