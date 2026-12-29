"""Indicative geometric check. No input photographs or network required.
Pozdnyakova tower. Distances in m in the local Smolensk frame.
The crest of the wall, damaged merlons and houses are estimated from
several different exposures. A refitted camera can be far from a catalogue pin.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "station"))
from geometry import fit, local
pri=dict(H=(21.,2.),H2=(3.,1.),Hw=(13.2,2.), hE=(36.,8),hC=(27.,6.), 
      dx=(895,24),dy=(-382,42),dz=(38,9),
      hx=(953,15),hy=(-217,29),hz=(7.,4.),hw=(10.,2.),ha=(-11.,20),height=(6.3,1.5),
      g=(-144,21.),top=(3.,1.), pc=(-156,15),pcy=(14.,2.),slot=(-81.,4.),off=(2.7,3.8),hc=(16.,3.),hcl=(5.,2.),
      cx=(955.4,16),cy=(-69,32),cz=(6.,4.),cross=(1.95,.36),lean=(.02,.08), 
      vk=(21,6),zb=(2.,1.8))
def model(H,H2,Hw,hE,hC,dx,dy,dz,hx,hy,hz,hw,ha,height,g,top,pc,pcy,slot,off,hc,hcl,cx,cy,cz,cross,lean,vk,zb):
    p={}
    for k,x,y in [('A',924.2,-206.2),('B',910.3,-203.9),('C',921.8,-218.7),
                  ('D',908.1,-216.1),('M',917.1,-205),('N',913.5,-217.1)]:
        p[k]=[x,y,H if k not in ('M','N')else Hw]
        p[k.lower()]=[x,y,0.];p[k+'2']=[x,y,H2]
    p.update(E=[987.8,-394.2,hE],E1=[997.1,-392.3,hE], E2=[978.7,-396.1,hE],
             J=[904.8,-333.1,hC],j=[904.8,-333.1,hC-13],F=[dx,dy,dz])
    move=local(hx,hy,ha)
    p.update(L=move(0,0,hz),l=move(0,0,hz-height),L1=move(hw/2,0,hz-.55*height),L2=move(-hw/2,0,hz-.55*height))
    p.update(V=[970.1,-16.5,vk],V1=[960.6,-14.5,vk],V2=[979.7,-18.5,vk],v=[970.1,-16.5,zb])
    def at(y,z):
        x=917.1+(y+205)*.162 if y < -79.7 else 937.4+(y+79.7)*.4523
        return [x,y,z]
    p.update(G=at(g,top),g=at(g,top-2.7),P=at(pc,pcy),K=at(slot,hc),k=at(slot+off,hcl),
             X=[cx+lean,cy,cz+cross],x=[cx,cy,cz])
    return p
views=[
 ('S863400',1200,779,958,-72,199,
  'A:510,401 B:647,406 C:498,412 a:502,643,1.3 m:575,642,1.6 M:585,505 A2:505,605 M2:579,609 J:425,482 j:423,562 F:332,420,1.2 L:248,545 L1:182,592 L2:315,594 l:248,631 P:747,432'),
 ('A0226',341,340,940,-115,183,
  'A:255,76 B:328,74 C:255,_,1.8 a:255,211,1.5 m:297,207,1.7 M:296,128,1.5 A2:255,190 M2:298,189 E:75,130 E1:57,131 E2:93,131 J:248,155 j:248,185 F:217,136 L:135,166 L1:104,188 L2:166,189 l:134,206'),
 ('A0807',553,362,937,-115,185,
  'A:328,83 a:329,289 m:390,284 M:388,162 A2:328,257 M2:390,257 E:64,152 E1:35,155 E2:93,154 F:292,162 L:148,217 L1:100,252 L2:197,252 l:146,278 G:502,231 g:502,318,2'),
 ('R264596',600,375,959,-63.7,205,
  'A:198,136 B:273,137 C:194,141 a:192,263 m:237,261 M:238,190 A2:194,243 M2:240,245 F:115,148 L:53,214 L1:14,242 L2:91,239 l:51,260 P:302,148 K:487,82,1.5 k:522,163,1.5 X:453,62 x:467,290'),
 ('A0037',481,316,960.3,-63.2,209,
  'A:43,126 B:119,127 C:39,132 a:38,251 m:82,248 M:82,179 A2:39,228 M2:83,231 P:149,139 K:331,72 k:359,161 X:398,100 x:406,289'),
 ('W165552',800,593,959.5,-65.7,216,
  'A:35,328 B:142,330 C:29,335 a:25,503,2 M:92,395 A2:25,473 P:184,345 K:438,256 k:481,362 X:666,99 x:686,438'),
 ('P1233595',246,164,939,-141,183,
  'A:210,21 M:_,64,1.6 a:211,138,1.3 A2:211,121 E:49,66 E1:32,68 E2:65,67 J:209,89,2 j:210,115,2',dict(dc=.124)),
  ]
# The main kink falls at a slope change close to the visible vertical scar.
# Test also the case where this identification is unreliable.
def run(**kw):return fit(pri,model,views,**dict(dict(h0=3.5,sh=3.,pitch=4.,noise=.0065,sf=.42),**kw))

import numpy as np

params={**pri,'h0p':(9.0,1.8),'offp':(10.,6.)}
def arch(h0p,offp,**kwargs):
 p=model(**kwargs)
 x,y,z=p['P']
 p['p']=[x+.162*offp,y+offp,z-h0p]
 return p
def ap(f=1.65,a=60,ini=(978,-49,215),kt=387,kb=398,**kw):
 v=('O907374531352',412,412,*ini,f'P:36,92,1.8 p:72,206,1.8 K:{kt},97,2 k:{kb},193,1.6',dict(noise=.011,sf=.47,f=f,sh=6.,h0=6.,dc=.127,xy=a,az=45))
 return fit(params,arch,views+[v],**dict(dict(h0=3.5,sh=3.,pitch=4.,noise=.0065,sf=.42,show=False),**kw))
if __name__ == '__main__':
 for kt,kb in [(387,398),(329,320)]:
  for f0 in (1.2,1.6,2.4):
   for xy,ini in [(60,(978,-49,215)),(135,(997,-101,253))]:
    r=ap(f0,xy,ini,kt,kb)
    cam,sd,e=r.data['O907374531352']
    print(kt,kb,f0,xy,'xy and az',cam[[0,1,3]].round().tolist(),'scatter',round(sd,1),'normalized crop focal length',round(cam[6],2),'largest residual',np.linalg.norm(r.err[-4:],axis=1).max().round(1))
