from lon2 import *
def ray(ph,px):
    a=back(ph,px,2,0.0); b=back(ph,px,2,1.0); return a,(b-a)
def tri(p1,x1,p2,x2):
    a,u=ray(p1,x1); b,v=ray(p2,x2); M=np.stack([u,-v],1); s,_,_,_=np.linalg.lstsq(M,b-a,rcond=None); P,Q=a+u*s[0],b+v*s[1]; return np.round((P+Q)/2,3),round(float(np.linalg.norm(P-Q)),3)
print('blk TL',tri('A',(325,176),'C',(586,182)),'TR',tri('A',(540,178),'C',(729,179))); print('BL/BR',tri('A',(310,188),'C',(545,205)))
print('slots',tri('A',(384,178),'C',(618,185)),tri('A',(478,179),'C',(676,183)))
print('trunnion cap-disc above barrel',tri('A',(432,255),'C',(593,250)),tri('A',(433,231),'C',(594,236)))
for n,px in dict(face=(65,466),ring=(88,460),collarEnd=(171,434),step=(445,347)).items(): print(n,back('C',px,0,0))
def wid(ph,a,b,z): 
    A=back(ph,a,2,z); B=back(ph,b,2,z); return round(float(np.linalg.norm(A-B)),3)
print('widths G ring at step',wid('G',(418,690),(558,690),2.9),'chase G',[wid('G',a,b,z) for a,b,z in (((400,800),(595,800),5.0),)],'port w', wid('A',(389.5,240),(474.5,240),.6))
print('step diam C',wid('C',(430,322),(458,362),2.93),'before',wid('C',(418,330),(440,374),3.1),'collar',wid('C',(82,430),(104,490),6.0),wid('C',(162,411),(180,456),5.5),wid('C',(170,410),(186,451),5.4))
print('G muzzle rings',wid('G',(318,1015),(693,1015),6.2),wid('G',(350,1005),(666,1005),6.25))
print('G trunnion disc/recoil cap',wid('G',(439,540),(529,540),.3),'yoke y',[back('G',(484,y),2,.3)[1] for y in (518,590,592)])
