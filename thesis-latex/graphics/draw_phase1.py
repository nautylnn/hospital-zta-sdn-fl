"""Phase 1 plates. Run from the thesis checkout, using the shared drawing primitives."""
from pathlib import Path
exec(Path(__file__).with_name('draw_figures.py').read_text(encoding='utf8').split("begin('paths',")[0])

begin('stages',276,'From the research question to an initial baseline','Project scope')
block(4,42,211,'01    Trust and control','Zero trust and SDN',N,P)
block(285,42,211,'02    Edge and IoT threats','DDoS, ransomware and botnets',N,P)
ar(216,62,283,62)
path([(391,84),(391,96),(109,96),(109,109)],B)
ar(391,96,391,109,T)
block(4,110,211,'EVE-NG network lab','Campus and compact OVS topologies',B,P)
block(285,110,211,'Centralized training','Labelled traffic and a neural model',T,Q)
ar(109,152,109,164,B);ar(391,152,391,164,T)
block(4,165,211,'Access policy','Segment traffic and reassess grants',B,P)
block(285,165,211,'Initial evaluation','Measure errors and design FL-IDS',T,Q)
path([(109,207),(109,219),(391,219),(391,207)],N,1.2,False,False)
ar(250,219,250,232,N,True)
box(4,234,492,37,N)
mid(250,249,'Phase 2    |    Federated training and automatic prevention',11,W,'b')
mid(250,263,'Compare with the baseline and measure delay, traffic and generalization.',10,W)

begin('reference18',227,'One platform, two verification paths','EVE-NG')
box(4,42,492,29,N)
mid(250,61,'EVE-NG   /   Lab definitions, guest images and virtual links',11,W,'b')
for x,title,s1,s2,goal,proof,col,bg in [
    (4,'Campus topology','7 vIOS L2 switches','4 virtual PCs and 1 Linux guest','Verify interface assignments','Trunk state and port inventory',B,P),
    (258,'Compact access topology','2 OVS switches and 3 clients','1 data-centre guest','Verify selective access','Gateway response and switch rules',T,Q)]:
    k=x+119
    ar(k,71,k,85,col)
    box(x,87,238,64,bg)
    mid(k,105,title,12,col,'b')
    mid(k,123,s1,10.6,N)
    mid(k,138,s2,10.6,N)
    ar(k,152,k,169,col)
    block(x,172,238,goal,proof,col,bg)

begin('flplan',248,'How a centralized baseline informs the edge design','FL-IDS design')
block(4,46,134,'Common model','Feature order and weights',B,P)
block(359,46,137,'Coordinator','Weighted average',N,P)
path([(358,66),(141,66)],N)
mid(248,56,'Next model version',10,N,'b')
for x,name in [(4,'Edge A'),(180,'Edge B'),(356,'Edge C')]:
    block(x,135,140,name,'Train on local records',T,Q)
    ar(x+70,106,x+70,134,B)
    line(x+70,177,x+70,191,T,1.4)
line(71,87,71,106,B,1.5);line(71,106,426,106,B,1.5)
mid(250,100,'Distribute the same starting weights',10,B,'b')
path([(74,191),(498,191),(498,95),(465,95),(465,88)],T)
mid(250,207,'Return parameter updates and sample counts',10,T,'b')
note(238,'Phase 1 specifies the interfaces. Phase 2 tests communication cost and privacy assumptions.')

begin('central18',250,'Centralized MLP on TON_IoT','Six inputs')
mid(196,55,'Predicted class',10,G,'b')
for x,s in [(145,'Benign'),(247,'DDoS')]:mid(x,74,s,11,N,'b')
for y,s in [(84,'Benign'),(139,'DDoS')]:
    txt(4,y+18,'Observed',10,G);txt(4,y+34,s,11,N,'b')
for x,y,n,s,fill,col in [(96,84,'15,831','True negatives',Q,T),(198,84,'127','False positives',H,R),(96,139,'321','False negatives',H,R),(198,139,'4,732','True positives',Q,T)]:
    box(x,y,98,51,fill);mid(x+49,y+23,n,16,col,'b');mid(x+49,y+40,s,10,col)
box(316,45,180,145,N)
for y,v,s in [(71,'97.87%','Accuracy'),(114,'93.65%','DDoS recall'),(157,'0.9548','DDoS F1')]:
    txt(328,y,v,15,W,'b');txt(328,y+15,s,10,W)
txt(4,209,'20,563 correct classifications out of 21,011 held-out observations',11,N,'b')
note(239,'The 321 missed DDoS observations account for 71.7% of all 448 errors.')
begin('split18',247,'Grouped TON_IoT evaluation','Centralized MLP')
block(4,43,205,'69,876 eligible flows','49,876 benign and 20,000 DDoS',N,P)
block(268,43,228,'34,870 distinct input vectors','Keep each group in one partition',B,P)
ar(210,63,266,63)
path([(382,85),(382,100),(77,100),(77,113)],B)
ar(248,100,248,113,B);path([(382,100),(422,100),(422,113)],B)
for x,title,sub in [(4,'Train    36,740','Pool training partitions'),(175,'Validate    12,125','Maximize DDoS F1'),(349,'Test    21,011','Count errors once fixed')]:
    block(x,114,146,title,sub,T,Q)
    ar(x+73,156,x+73,176)
ar(151,192,173,192);ar(322,192,347,192)
for x,s in [(4,'Fit six-input MLP'),(175,'Cutoff  0.502826'),(349,'20,563 correct')]:
    box(x,177,146,30,N);mid(x+73,196,s,11,W,'b')
note(236,'Grouping prevents exact vector overlap. The training and test sets still share 37 source addresses.')
c.save()
