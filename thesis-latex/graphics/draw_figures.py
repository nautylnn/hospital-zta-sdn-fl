"""Regenerate the vector plates from the thesis folder with Python, ReportLab and Windows fonts."""
import math,json,os
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
base=Path(__file__).resolve().parent
os.chdir(base)
for k,f in zip('rbm',['times','timesbd','consola']):
    pdfmetrics.registerFont(TTFont(k,str(Path(os.getenv('WINDIR','C:/Windows'))/'Fonts'/(f+'.ttf'))))
N='#151515';B='#333333';T='#666666';R='#484848';G='#333333';L='#B0B0B0';W='#FFFFFF';P='#F4F4F4';Q='#EDEDED';H='#E4E4E4'
c=None
def begin(name,h,title,tag):
    global c,F
    if c:c.save()
    F=name
    c=canvas.Canvas(name+'.pdf',pagesize=(500,h),bottomup=0,invariant=1)
    c.setTitle(title)
    line(1,3,499,3,N,1.6)
    txt(4,22,title,13,N,'b')
    txt(496,21,tag.upper().replace('KIB','KiB'),9,T,'b','r')
    line(1,31,499,31,L)
def txt(x,y,s,z=11,col=N,font='r',a='l',limit=500):
    w=pdfmetrics.stringWidth(s,font,z)
    if w>limit: z*=limit/w; w=limit
    if z<8.85 or (a=='l' and x+w>500) or (a=='r' and x-w<0): print(F,s,z,x,w)
    c.setFont(font,z); c.setFillGray(1 if col==W else 0)
    {'l':c.drawString,'c':c.drawCentredString,'r':c.drawRightString}[a](x,y,s)
def mid(x,y,s,*args,**kw):txt(x,y,s,*args,a='c',**kw)
def style(col,w,d):
    c.setStrokeColor(HexColor(col));c.setLineWidth(w);c.setDash([4,3] if d else [])
def line(x,y,X,Y,col=L,w=1,d=False):
    style(col,w,d);c.line(x,y,X,Y)
def box(x,y,w,h,bg=P,stroke=None,r=3):
    style(stroke or bg,1,False);c.setFillColor(HexColor(bg));c.roundRect(x,y,w,h,r,stroke=int(bool(stroke)),fill=1)
def dot(x,y,r,col,inner=None):
    style(col,1.4,False);c.setFillColor(HexColor(inner or col));c.circle(x,y,r,fill=1,stroke=1)
def path(pts,col=T,w=1.5,d=False,arrow=True):
    for p,q in zip(pts,pts[1:]):line(*p,*q,col,w,d)
    if arrow:
        x,y=pts[-1];X,Y=pts[-2];ang=math.atan2(y-Y,x-X)
        for a in [ang+.5,ang-.5]:line(x,y,x-6*math.cos(a),y-6*math.sin(a),col,w)
def ar(x,y,X,Y,col=T,d=False):path([(x,y),(X,Y)],col,d=d)
def chip(x,y,s,col=T):
    dot(x,y,9,col);mid(x,y+3.6,s,10,W,'b')
def note(y,s):line(2,y-13,498,y-13,L);txt(4,y,s,10,G,limit=492)
def block(x,y,w,title,sub,col=N,bg=P):
    box(x,y,w,41,bg);box(x,y,3,41,col,r=0)
    mid(x+w/2,y+16,title,11.6,col,'b',limit=w-10);mid(x+w/2,y+32,sub,10,G,limit=w-9)
def icon(x,y,k,col=B):
    if k=='pc':
        box(x-15,y-12,30,19,W,col);box(x-12,y-9,24,13,P)
        line(x,y+7,x,y+12,col,2);line(x-9,y+12,x+9,y+12,col,2)
    if k=='sw':
        box(x-23,y-10,46,20,col)
        for u in range(5):box(x-19+u*8,y-1,5,6,W,r=0)
        line(x-18,y-5,x+16,y-5,W)
    if k=='user':
        dot(x,y-6,6,col,W);box(x-11,y+2,22,10,W,col,5)
    if k=='db':
        for j in [-10,-2,6]:box(x-14,y+j,28,6,W,col,1);dot(x-10,y+j+3,.65,col)
    if k=='gate':
        path([(x,y-14),(x+12,y-9),(x+10,y+5),(x,y+14),(x-10,y+5),(x-12,y-9),(x,y-14)],col,1.5,False,False)
        path([(x-6,y),(x-1,y+5),(x+6,y-5)],col,2,False,False)

begin('paths',222,'How the evidence reaches the prototype','Study design')
for j,(a,b,d,e,f,g) in enumerate([
('Public benchmarks','Three separate corpora','Feature ablation','Centralized models','Selection evidence','Macro F1 and false alarms'),
('TON subset','69,876 eligible records','Federated training','3 workers  /  60 rounds','Exported scorer','Selected observations'),
('Campus design','Segmented services','Print policy','Role and device checks','Operator review','Temporary OVS rules')]):
    y=41+57*j;col=[B,T,N][j]
    for x,s,u in [(4,a,b),(178,d,e),(352,f,g)]:block(x,y,144,s,u,col,Q if j==1 else P)
    ar(151,y+20,174,y+20,col,j==2);ar(325,y+20,348,y+20,col)
ar(424,141,424,153,T)
note(215,'Dashed link = design constraint. Only the TON training branch produces the demonstration model.')

begin('zta',244,'Two decisions at the policy boundary','Proposed architecture')
for x,s,t,k in [(85,'Subject','Issuer and account','user'),(250,'Entitlement','Role in local roster','db'),(415,'Endpoint','Binding and hold','pc')]:
    icon(x,55,k);mid(x,83,s,11.5,N,'b');mid(x,97,t,10,G)
    path([(x,103),(x,112),(250,112)],B,1,False,False)
ar(250,112,250,122,B)
box(85,125,330,34,N);mid(250,146,'Policy engine   /   evaluate action, context and lifetime',11,W,'b')
for x in [119,381]:path([(250,159),(250,170),(x,170),(x,184)])
block(5,187,228,'Application enforcement','Gateway releases or denies one job',T,Q)
block(267,187,228,'Network enforcement','Operator approves a scoped switch action',R,H)

begin('identities',203,'Three identities behind a print request','Proposed controls')
for x,t,s,k,sub in [(82,'Person','Directory entitlement','user','May this user print?'),(250,'Device','Current attachment','pc','Is this host eligible?'),(418,'Gateway service','Workload identity','gate','Who submits the job?')]:
    icon(x,57,k);mid(x,88,t,12,N,'b');mid(x,105,s,10.5,G);mid(x,120,sub,10,B,'b')
    ar(x,128,x,145)
block(4,149,295,'Gateway decision','Bind the subject and endpoint to one job',T,Q)
block(351,149,145,'Backend queue','Verify the calling service',B,P)
ar(302,170,347,170);mid(324,161,'job',9,G)

begin('sdnproof',222,'How to verify a switch update','Proposed checks')
for x,s in [(48,'Stage'),(167,'Evidence to retain'),(337,'Question to resolve')]:txt(x,50,s,10,B,'b')
line(21,68,21,202,T,1.4)
for i,(a,b,d) in enumerate([('Review','Git revision and inventory','Who approved this scope?'),('Identify','DPID and port bindings','Is this the intended bridge?'),('Compile','Matches and priorities','Do the rules conflict?'),('Validate','Target and control cases','Are required paths preserved?'),('Read back','Actions and timeouts','Did the switch install the plan?'),('Observe','Independent service probes','Did access recover as intended?')]):
    y=69+26*i
    if i%2:box(37,y-11,459,23,P)
    chip(21,y,str(i+1),T if i>3 else B)
    for x,s,z,f in [(48,a,11,'b'),(167,b,10.5,'r'),(337,d,10.5,'r')]:txt(x,y+4,s,z,N,f,limit=157)

begin('workflow',249,'From source records to a frozen test','Centralized benchmark')
for x,t,s in [(82,'Edge-IIoTset','Packet records'),(250,'TON_IoT','Connections'),(418,'CICIDS2017','Flow records')]:
    mid(x,53,t,12,B,'b');mid(x,69,s,10.5,G);ar(x,75,x,90,B)
box(4,93,492,33,N);mid(250,114,'Repeat independently per corpus   /   scope labels and audit fields',11.5,W,'b')
for i,(a,b) in enumerate([('Training','Fit transforms and models'),('Validation','Select settings and cutoff'),('Test','Score frozen candidates')]):
    x=4+168*i;ar(x+78,127,x+78,141,B)
    block(x,144,156,a,b,T if i==2 else B,Q if i==2 else P)
for x in (82,250,418):path([(x,185),(x,198),(250,198)],T,1,False,False)
ar(250,198,250,211)
mid(250,228,'Compare full, restricted and port-free inputs within each corpus',11,N,'b')
mid(250,242,'The integration experiment uses a separate grouped TON split.',10,G)

begin('models',231,'What each neural model reads','Centralized study')
for i,(a,b,d) in enumerate([('Dense','All fields together','Fully connected layers'),('1D CNN','Adjacent fields','Local convolutions'),('BiLSTM','Both field directions','Two recurrent layers'),('CNN + BiLSTM','Pooled feature sequence','Convolution, then recurrence')]):
    y=50+i*30
    if i==3:box(3,y-13,494,27,Q)
    txt(10,y+4,a,11,T if i==3 else N,'b')
    for j in range(7):box(114+j*9,y-5,6,10, T if i==3 or (i==1 and 1<=j<=3) else B if i==0 else L,r=1)
    if i==2:ar(114,y-5,174,y-5,B);ar(174,y+5,114,y+5,T)
    txt(194,y+4,b,10.5,N);txt(350,y+4,d,10.5,G,limit=145)
txt(5,175,'Hybrid example   /   46 fields, batch size B',10,B,'b')
for i,(s,t) in enumerate([('Reshape','B × 1 × 46'),('Conv 1D','B × 32 × 46'),('Pool by 2','B × 32 × 23'),('Permute','B × 23 × 32')]):
    x=4+i*127;block(x,182,110,s,t)
    if i<3:ar(x+112,202,x+124,202)
eda=json.loads(Path('counts.json').read_text())
clients=[('Edge A',eda['edge-a']),('Edge B',eda['edge-b']),('Edge IoMT',eda['edge-iomt'])]
begin('skew',169,'How uneven are the training clients?','TON subset')
for x,s,col in [(4,'Client',N),(103,'Class share',N),(310,'Benign',B),(377,'DDoS',R),(445,'DDoS %',R)]:txt(x,52,s,10,col,'b')
for i,(s,v) in enumerate(clients):
    a,b=v['normal'],v['ddos'];p=b/(a+b);y=72+28*i
    txt(4,y+4,s,11,N,'b');box(103,y-7,184,14,B,r=0);box(287-184*p,y-7,184*p,14,R,r=0)
    for x,n,col in [(349,f'{a:,}',B),(408,f'{b:,}',R),(492,format(p,'.3%') if i==2 else format(p,'.2%'),N)]:txt(x,y+4,n,11,col,'b','r')
note(162,'Bars show within-client shares. Edge IoMT has just 7 DDoS observations among 15,540 rows.')

begin('round',224,'How the three clients update one model','FedAvg  /  60 rounds')
box(60,44,340,30,N);mid(230,63,'Coordinator distributes the same model to all clients',11,W,'b')
for i,(s,v) in enumerate(clients):
    x=77+153*i;n=sum(v.values());ar(x,75,x,94,B)
    box(x-70,97,140,59,P);mid(x,114,s,11,N,'b');mid(x,131,f'{n:,} training rows',10.5,G)
    mid(x,147,f'{n/36740:.2%} weight',10.5,T,'b');ar(x,157,x,175)
box(60,178,340,32,T);mid(230,198,'Aggregate local models by sample count   /   36,740 rows',11,W,'b')
path([(400,194),(468,194),(468,59),(404,59)],B,1.5,True)
box(440,109,56,32,W);mid(468,120,'Next',10,B,'b');mid(468,134,'round',10,B,'b')

begin('campus',253,'Dual-core campus and protected zones','Design intent')
for x,t,s in [(90,'Core 01','Preferred for A and DC'),(291,'Core 02','Preferred for B and IoMT')]:
    icon(x,55,'sw',B if x==90 else T);mid(x,82,t,12,N,'b');mid(x,97,s,10,G)
line(114,55,267,55,N,1.8);mid(190,48,'Core link',9,G)
box(391,42,105,52,H);mid(443,58,'Perimeter',11,R,'b');mid(443,73,'Firewall / DMZ',10,R);mid(443,87,'VLAN 210',10,R)
line(315,55,391,55,R,1.5,True)
for y,x,col in [(117,90,B),(138,291,T)]:
    line(x,102,x,y,W,5);line(x,102,x,y,col,1.7);line(54 if y==117 else 72,y,426 if y==117 else 444,y,col,1.7)
for i,(t,s,sub) in enumerate([('Building A','10, 20, 30, 230','Access'),('Building B','60, 70, 80, 220','Access'),('Medical IoT','300','Device segment'),('Data centre','200','Shared services')]):
    x=63+i*124;box(x-58,161,116,60,P)
    for X,y,col in [(x-9,117,B),(x+9,138,T)]:
        if y==117:line(X,133,X,143,W,6)
        line(X,y,X,161,col,1.7);dot(X,y,2,col)
    mid(x,178,t,11,N,'b');mid(x,194,'VLAN '+s,10,B);mid(x,210,sub,9.8,G)
note(245,'Parallel rails show separate core paths. The dashed perimeter connection remains to be verified.')

begin('compact',256,'Review lab attachment map','Generated inventory')
for x,t,s,n in [(76,'Control host','192.168.10.151','1'),(228,'Test host','192.168.10.152','2'),(407,'Client B','192.168.60.151','1')]:
    icon(x,55,'pc');mid(x,82,t,11.5,N,'b');mid(x,97,s,10.5,G,'m')
    line(x,101,x,131,B,1.5);chip(x,116,n,B)
for x,w,t,s,gw in [(152,286,'OVS-A','10.99.0.21','192.168.10.1'),(407,170,'OVS-B','10.99.0.22','192.168.60.1')]:
    box(x-w/2,131,w,31,N);mid(x,150,t+'   /   '+s,11,W,'b')
    line(x,162,x,205,T,1.5);txt(x-5,177,'Port 10',10,T,'b','r');txt(x-5,193,gw,10,G,'m','r')
box(10,205,482,26,Q);mid(251,222,'DC guest    /    Gateway services, policy decisions and FL coordinator',11,T,'b')
mid(250,248,'Circles = access ports. Switch labels show management IPs. Uplinks show gateway IPs.',10,G)

begin('print',243,'One request, two different permissions','Local application test')
xs=[67,244,433]
for x,s,k in zip(xs,['Browser','Print gateway','Policy and sink'],['user','gate','db']):
    icon(x,54,k);mid(x,82,s,11.5,N,'b');line(x,89,x,232,L,1,True)
for a,b,y,s,col in [(67,244,109,'Request a job',B),(244,67,136,'Challenge  /  120 s job',B),(67,244,163,'Confirm with fresh TOTP',B),(244,433,163,'Check role, binding and hold',T)]:
    ar(a,y,b,y,col);mid((a+b)/2,y-6,s,10.2,col,'b')
for y,t,s,col,bg in [(181,'Student   /   403','Valid proof, no print entitlement',R,H),(210,'Lecturer   /   200','Eligible job accepted by simulated sink',T,Q)]:
    box(7,y,486,24,bg);txt(16,y+16,t,11,col,'b');txt(244,y+16,s,10.6,col,'b')


begin('act',217,'From a flow score to a temporary restriction','Supervised response')
for i,(s,b) in enumerate([('Validate alert','Source, age and binding'),('Check review threshold','Score of at least 0.80'),('Obtain approval','Operator confirms scope'),('Enforce for 60 seconds','Two drops and a print hold')]):
    y=53+41*i;col=B if i<2 else T
    if i!=3:ar(21,y+10,21,y+29,col)
    chip(21,y,str(i+1),col);txt(42,y,s,11.5,col,'b');txt(42,y+14,b,10.5,G)
    ar(212,y+3,257,y+3,R if i<3 else T,True)
    box(261,y-9,234,26,H if i<3 else Q)
    txt(269,y+8,['Invalid evidence  /  reject','Lower score  /  no switch action','Rejected or stale  /  do not apply','Verify the target and its neighbour'][i],10.4,R if i<3 else T,'b')
note(211,'The 0.80 threshold belongs to the review configuration. The model alone cannot change a switch.')

begin('ablate',206,'Macro F1 loss after removing ports','Centralized tests')
for x,s in [(7,'Model'),(165,'CICIDS2017'),(296,'TON_IoT'),(427,'Edge-IIoTset')]:mid(x if x!=7 else 46,52,s,10.5,B,'b')
for i,(s,v) in enumerate([('LightGBM',[9,12,266]),('XGBoost',[7,25,316]),('Dense',[9,40,390]),('Hybrid',[10,34,295])]):
    y=74+28*i;txt(7,y+4,s,11,N,'b')
    for x,n in zip([165,296,427],v):
        box(x-63,y-12,126,24,P)
        box(x-63,y-12,126*n/390,24,'#BCBCBC',r=0)
        mid(x,y+4,f'{n/10000:.4f}',11.5,N,'b')
note(193,'Shared bar scale from 0 to 0.0390. Loss = restricted score with ports minus score without ports.')

begin('volume',192,'Two-way parameter traffic per client','Estimate  /  KiB per round')
for x,s,col in [(153,'Dense',B),(343,'CNN + BiLSTM',T)]:box(x-18,43,11,10,col);txt(x,52,s,10.5,col,'b')
for i,(s,a,b) in enumerate([('Edge-IIoTset',7400,44400),('TON_IoT',48000,170700),('CICIDS2017',54400,14100)]):
    y=78+i*34;txt(6,y+4,s,11,N,'b')
    for yy,n,col in [(y-7,a,B),(y+7,b,T)]:
        v=n/128;w=v/1400*345;box(104,yy-5,w,10,col,r=0);txt(110+w,yy+3.6,f'{v:,.1f}',10,col,'b')
line(104,64,104,160,N)
note(185,'One FP32 download and upload = 8 bytes per parameter. Transport and metadata are excluded.')

begin('bootstrap',175,'Uncertainty across feature groups','2,000 paired draws')
recheck=json.loads(Path('../analysis/recheck.json').read_text())
f=lambda v:105+(v-.5)*419
for i in range(6):
    x=f(.5+.1*i);line(x,57,x,137,L);mid(x,50,f'{.5+.1*i:.1f}',9.5,G)
mid(402,50,'Median   [2.5%, 97.5%]',10.5,N,'b')
for i,s in enumerate(['FedAvg  /  6','FedAvg  /  10','Review 0.80']):
    lo,m,hi=[v[i] for v in recheck['percentiles']];y=68+i*29;col=[B,T,R][i]
    txt(4,y+4,s,11,col,'b');line(f(lo),y,f(hi),y,col,3)
    for x in [lo,hi]:line(f(x),y-5,f(x),y+5,col,1.4)
    dot(f(m),y,4,col,W);mid(409,y+4,f'{m:.4f}   [{lo:.4f}, {hi:.4f}]',10.3,N,'m')
note(167,'DDoS-class F1. Entire six-field groups are resampled together, preserving repeated observations.')

begin('conditional',205,'Which positives reach the review queue?','Recall by traffic group')
for i,(s,col) in enumerate(zip(['6 fields','10 fields','Review 0.80'],[B,T,R])):
    x=173+i*126;mid(x+36,52,s,11,col,'b')
    for j,(name,n,vals) in enumerate([('TCP with reply',3652,[3458,3467,2725]),('UDP with reply',1189,[1163,1024,0]),('No reply',212,[0,0,0])]):
        y=75+j*38
        if not i:txt(5,y,name,11,N,'b');txt(5,y+14,f'{n:,} positives',10,G)
        v=vals[i]/n
        mid(x+36,y,f'{v:.2%}',11.4,col,'b')
        box(x-16,y+7,104,7,P,r=0)
        if v:box(x-16,y+7,v*104,7,col,r=0)
        else:line(x-16,y+6,x-16,y+15,col,2)
note(196,'Review uses the ten-field score at 0.80. Of 1,261 UDP positives, 72 belong to the no-reply group.')

begin('controlcases',175,'Why the control endpoint matters','Offline rule checks')
for i,s in enumerate(['Isolated','Restrict one','Hold all']):
    x=135+i*124;mid(x+47,51,s,11,N,'b')
    for j,(lab,n,total) in enumerate([('OVS-A',[8,4,0][i],44),('OVS-B',[4,0,0][i],20)]):
        y=71+j*41
        if not i:txt(6,y+5,lab,11,N,'b');txt(6,y+20,f'{total} test cases',10,G)
        for k in range(total):box(x+(k%11)*8.6,y+6*(k//11),7,4,T if k<n else '#DDDDDD',r=0.5)
        txt(x-5,y+9,str(n),11.5,T if n else R,'b','r')
note(166,'Each mark is one test case. Numbers count forwarded cases. The remaining cases are drops.')

begin('admission',195,'Can two sources share a feature contract?','Future experiment')
for y,t,s,k,b in [(45,'Permitted PCAP','Packet observations','Common flow meter','Freeze accounting rules'),(98,'Published export','Existing records','Source adapter','Map labels and units')]:
    block(4,y,135,t,s);ar(142,y+20,163,y+20);block(166,y,146,k,b,B)
    path([(312,y+20),(334,y+20),(334,91),(357,91)],T)
box(360,61,136,61,Q);mid(428,80,'Conformance test',11,T,'b');mid(428,96,'Direction, counters',10,G);mid(428,110,'and event boundaries',10,G)
path([(428,122),(428,148),(380,148),(380,160)],T)
path([(428,148),(122,148),(122,160)],R,1.4,True)
for x,col,bg,s in [(4,R,H,'Unresolved   /   evaluate separately'),(257,T,Q,'Compatible   /   admit to local split')]:
    box(x,162,239,26,bg);mid(x+119,179,s,10.7,col,'b')

begin('recovery',219,'Selective restriction on OVS-A','Archived OVS dummy test')
for x,s in zip([181,300,429],['Before approval','During hold','After 62 s wait']):mid(x,54,s,11,N,'b')
for j,(s,t,v) in enumerate([('Port 2','Target  /  gateway',['Output 10','Drop','Output 10']),('Port 1','Control  /  gateway',['—','Output 10','—']),('Port 2','Target  /  peer',['Drop','—','—'])]):
    y=79+41*j
    txt(5,y,s,11,N,'b');txt(5,y+14,t,10,G)
    for x,r in zip([181,300,429],v):
        col,bg={ 'Drop':(R,H),'Output 10':(T,Q),'—':(G,P)}[r]
        box(x-53,y-11,106,33,bg);mid(x,y+9,r,11,col,'b')
note(210,'A dash marks an untested combination. The last column is a probe after a wait, not an expiry timestamp.')
begin('integration',260,'How a model score affects access to printing','Integration example')
for x,s,t in [(2,'1    Learning','Offline'),(171,'2    Decision','Local replay'),(340,'3    Enforcement','Lab only')]:
    box(x,42,158,29,N);mid(x+79,60,s,11.5,W,'b')
for x,k,a,b,col in [(81,'db','Grouped TON flows','3 local workers',B),(250,'gate','Alert validation','Age and attachment',T),(419,'sw','OVS-A  /  port 2','Two drop rules',R)]:
    icon(x,93,k,col);mid(x,121,a,11.5,col,'b');mid(x,136,b,10.4,G)
for x in (165,334):line(x,79,x,220,L,1,True)
ar(81,143,81,162,B)
ar(250,143,250,162,T)
for x,a,b,col,bg in [(2,'Round 60 model','10 fields  /  FedAvg',B,P),(171,'Operator review','0.954449 > 0.80',T,Q),(340,'60-second hold','Print request denied',R,H)]:
    block(x,167,158,a,b,col,bg)
path([(79,208),(79,217),(165,217),(165,94),(214,94)],B)
box(135,83,60,20,W);mid(165,96,'Replay',9.7,B,'b')
path([(250,208),(250,217),(334,217),(334,94),(381,94)],T)
path([(334,157),(419,157),(419,165)],T)
box(300,75,68,16,W);mid(334,86,'Approved',9.6,T,'b')
mid(250,230,'The selected flow is mapped to a lab endpoint. No live hospital traffic is involved.',10.5,G)
note(253,'Approval triggers both controls. A denied print job alone cannot prove that a switch changed state.')
c.save()
