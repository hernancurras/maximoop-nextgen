# hand check of the lead-to-fin joint. All loads and strengths are assumptions.
import numpy as np
g=9.81; m=10.8; W=22.5; r=np.array([586,660,734.]); aft=873; h=57; H=122
stud=36.6*450; lead_shear=5.; thr=np.pi*8*(80-7-4)*lead_shear   # N per stud: A4-70 proof load; thread shear in lead
rows=[]
def side(n,M,note):          # sideways bending on studs at y=0, pressing on the edge of the joint face
    T=M*1e3/11/3; rows.append((n,'%.0f N m'%M,'%.0f N per stud'%T,'stud %.0fx, lead thread %.1fx'%(stud/T,thr/T),'glass alone %.1f MPa'%(M*1e3/33/(370*1.2)),note))
side('knockdown/roll 3 g',3*m*g*h/1e3,''); side('laid or dropped on its side, 3x half weight at the tip',3*W*g/2*H/1e3,'')
F=2*W*1.5**2/2/.015; M=F*.1; k=aft-r; T=M*1e3*k.max()/(k**2).sum()
print('grounding 1.5 m/s, 15 mm stop, peak = 2x mean: F %.0f N, pitch %.0f N m, fwd stud %.0f N, shear per stud %.0f N, lead bearing %.1f MPa'%(F,M,T,F/3,F/3/(8*16)))
for x in rows: print(x)
print('proof',stud,'thread',thr); T=2.; P=T/(.2*.008); print('nut 2 N m -> %.0f N each, on PETG %.2f MPa'%(P,3*P/(176*18-3*57)))
M=3*W*g/2*H/1e3; 
for n,w,L in(('hull',29.8,350),('mould',33.6,360)):   # floor bonded into the fin on both sides, 30 mm deep
    print(n,'floor side bond: drop %.2f MPa, hanging 3 g %.3f MPa, grounding shear %.2f MPa'%(M*1e3/w/(L*30),3*m*g/(2*L*30),F/(2*L*30)))
