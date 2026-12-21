"""Source for the bundled illustrations. Each recipe returns an editable scene v1."""
from math import cos, sin, exp, hypot, pi, sqrt
from visuals import Canvas, BLUE, GOLD, INK, LINE, MIST, MUTED, ORANGE, PLUM, TEAL, WHITE, tint


def schematic(name, note):
    return Canvas(name, note="Schematic. " + note)


def patch_order(focus=2):
    """Four patches of the same pixel landscape in row-major order, before projection."""
    if focus not in (1,2,3,4):
        raise ValueError('Focus is a one-based patch index')
    c = schematic('patch-order', 'Split into four disjoint patches in row-major order, before embedding.')
    colors = ['#B5E2F7','#83C9EB','#FFB34B','#FFD876','#467994','#32668B','#175375','#73BAAF','#40978F']
    pixels = ['11111111','00000220','00000330','00400000','04550440','45665554','77778887','88877788']
    def tile(name, x, y, s, j):
        for r in range(4):
            for col in range(4):
                v = pixels[r+4*(j//2)][col+4*(j%2)]
                c.box(f'{name}.r{r}.c{col}', x+col*s, y+r*s, s, s, colors[int(v)], WHITE, .35)
        if j+1==focus:
            c.box(name+'.selection', x-1,y-1,s*4+2,s*4+2,'none',ORANGE,2.6,role='correspondence')
    for j in range(4):
        tile(f'patch{j+1}', 9+66*(j%2), 24+66*(j//2), 15.5, j)
        x=192+51*j
        tile(f'ordered{j+1}',x,66,11.5,j)
        c.label(f'index{j+1}',x+23,130,j+1,16,ORANGE if j+1==focus else MUTED,bold=j+1==focus)
    c.arrow('flatten',[(146,88),(183,88)])
    return c.scene


def local_filter(data=((0,.2,.5,.7),(.3,.8,.6,.2),(.2,.7,1,.1),(.1,.4,.1,0)),
                 kernel=((.1,.2),(.3,.4)), index=(1,1)):
    """Valid 2x2 cross-correlation, no bias, normalized nonnegative kernel."""
    if len(data)!=4 or any(len(row)!=4 for row in data) or len(kernel)!=2 or any(len(row)!=2 for row in kernel):
        raise ValueError('Expected a 4×4 input and a 2×2 filter')
    if abs(sum(map(sum,kernel))-1)>1e-8 or any(i not in range(3) for i in index):
        raise ValueError('Use a normalized kernel and an output (row, column) in 0..2')
    i,j=index
    out=[[sum(kernel[a][b]*data[r+a][k+b] for a in range(2) for b in range(2))
          for k in range(3)] for r in range(3)]
    c=schematic('local-filter','Stride 1, valid cross-correlation with a normalized 2×2 kernel. '
                f'Zero-based output {index} is {out[i][j]:.4g}.')
    c.matrix('image',7,35,data,27)
    c.matrix('filter',161,55,kernel,34,TEAL)
    c.matrix('result',291,39,out,33)
    c.box('image.window',7+27*j,35+27*i,54,54,'none',ORANGE,2.6,role='correspondence')
    c.box('result.window',291+33*j,39+33*i,33,33,'none',ORANGE,2.6,role='correspondence')
    c.op('multiply',138,89,'×')
    c.arrow('reduce',[(235,89),(282,89)])
    c.label('reduce.sum',258,71,'Σ',20)
    for n,x,v in [('x',61,'X'),('k',195,'K'),('y',340,'Y')]:
        c.label(n,x,159,v,18,TEAL if n=='k' else BLUE,math=True)
    return c.scene


def scale_pyramid():
    """Preserve one spatial region through exact twofold average pooling."""
    c=schematic('scale-pyramid','Two successive 2×2 mean pools, stride 2. The outlined region has identical support.')
    data=[[.07+.93*exp(-((r-2.1)**2+(k-5.3)**2)/7) for k in range(8)] for r in range(8)]
    for stage,(x,y,d) in enumerate(((84,85,9.5),(242,85,13),(363,85,15))):
        n=len(data)
        def iso(r,k):
            return (x+d*(k-r), y+d*.62*(k+r-n))
        def face(r,k,s):
            return [iso(r,k),iso(r,k+s),iso(r+s,k+s),iso(r+s,k)]
        for r,row in enumerate(data):
            for k,v in enumerate(row):
                c.path(f'map{stage}.r{r}.c{k}',face(r,k,1),WHITE,1,
                       fill=tint(BLUE,.12+.88*v),closed=True,role='cell').update(semantic_color=True,value=v)
        c.path(f'map{stage}.focus',face(0,n//2,n//2),ORANGE,2.4,closed=True,role='correspondence')
        c.label(f'size{stage}',x,152,f'{n} × {n}',16,MUTED)
        data=[[sum(data[r+a][j+b] for a in range(2) for b in range(2))/4
               for j in range(0,n,2)] for r in range(0,n,2)]
    for i,(l,r) in enumerate(((163,185),(297,328))):
        c.arrow(f'pool{i}',[(l,85),(r,85)])
        c.label(f'pool{i}.label',(l+r)/2,64,'↓2',16,TEAL)
    return c.scene


def skip_fusion():
    c=schematic('skip-fusion','Each decoder merges its upsampled input and a same-resolution skip. '
                'C means channel concatenation, followed by refinement. Scale factors are illustrative.')
    for idx,(x,y,w,h,step) in enumerate(((10,12,42,43,4),(75,69,34,33,4),(171,129,28,26,4))):
        c.stack(f'enc{idx}',x,y,w,h,BLUE,count=3,step=step)
    c.arrow('down1',[(35,64),(35,90),(72,90)])
    c.arrow('down2',[(96,111),(96,146),(168,146)])
    c.label('down1.s',51,107,'↓2',15,MUTED)
    c.label('down2.s',129,130,'↓2',15,MUTED)
    for level,(l,y,cx,x1,w,h) in enumerate(((60,38,318,341,42,43),(117,90,242,264,34,33))):
        c.arrow(f'skip{level}',[(l+1,y),(cx-12,y)],BLUE)
        c.op(f'concat{level}',cx,y,'C',TEAL,11)
        c.arrow(f'refine{level}',[(cx+11,y),(x1-2,y)],TEAL,head=6)
        c.stack(f'dec{level}',x1,y-h/2-4,w,h,TEAL)
    c.arrow('up1',[(208,146),(242,146),(242,102)],TEAL)
    c.arrow('up2',[(307,90),(318,90),(318,50)],TEAL)
    c.label('up1.ratio',261,128,'↑2',15,TEAL)
    c.label('up2.ratio',337,77,'↑2',15,TEAL)
    return c.scene


def masked_attention(scores=(.6,1.7,-.3,2.2,1.2), row=2):
    """Softmax on the allowed prefix only. Values are fixed, schematic channel vectors."""
    n=5
    if len(scores)!=n or row not in range(n):
        raise ValueError('Expected five logits and a query row in 0..4')
    permitted=scores[:row+1]
    raw=[exp(v-max(permitted)) for v in permitted]
    weights=[v/sum(raw) for v in raw]+[0.]*(n-row-1)
    values=[[.15,.8,.6],[.9,.3,.1],[.5,.4,.85],[.4,.7,.9],[.8,.55,.25]]
    out=[sum(w*v[k] for w,v in zip(weights,values)) for k in range(3)]
    c=schematic('masked-attention','One query after causal masking and row softmax, then a weighted sum of '
                f'values. Query {row+1}, probabilities ' + ', '.join(f'{v:.3f}' for v in weights)+'.')
    # The left view encodes support, not a second set of probabilities.
    c.matrix('support',9,39,[[.46 if j<=i else None for j in range(n)] for i in range(n)],20,BLUE)
    c.box('query',9,39+20*row,100,20,'none',ORANGE,2.3,role='correspondence')
    y=49+20*row
    c.arrow('read',[(111,y),(140,y)],ORANGE)
    for j,w in enumerate(weights):
        y=41+j*20
        c.box(f'alpha.base{j}',144,y,71,15,MIST)
        if w>1e-5:
            c.box(f'alpha.weight{j}',144,y,71*w,15,ORANGE).update(value=w)
        if j>row:
            c.path(f'alpha.blocked{j}',[(174,y+12),(184,y+3)],MUTED,1.5)
    c.op('prod',232,89,'×')
    c.matrix('v',250,39,values,20,TEAL)
    c.arrow('sum',[(315,89),(368,89)])
    c.label('sum.axis',341,71,'Σ',19)
    c.matrix('out',373,63,[[v] for v in out],17,PLUM)
    for i,(x,t) in enumerate(((59,'Causal'),(179,'Softmax'),(280,'V'))):
        c.label(f'name{i}',x,158,t,16,MUTED,math=i==2)
    return c.scene


def expert_routing(scores=(.11,.48,.08,.33)):
    """Select the largest two probabilities and renormalize on those experts."""
    if len(scores)!=4 or any(v<0 for v in scores) or abs(sum(scores)-1)>1e-8:
        raise ValueError('Expected four router probabilities summing to one')
    chosen=sorted(range(4),key=lambda j:-scores[j])[:2]
    if scores[chosen[1]]<=0:
        raise ValueError('Two experts must have nonzero mass')
    total=sum(scores[i] for i in chosen)
    c=schematic('expert-routing','Top 2 of four experts, ties broken by index. Shown weights are renormalized '
                'on the selected set and rounded. Only active experts receive the token.')
    c.matrix('token',7,54,[[v] for v in [.4,.9,.25,.72]],18)
    c.path('bus',[(26,90),(46,90)],BLUE)
    sy=[27,69,111,153]
    c.path('gate',[(46,sy[0]),(46,sy[-1])],BLUE)
    for j,y in enumerate(sy):
        active=j in chosen
        color=TEAL if active else LINE
        c.path(f'route{j}.score',[(46,y),(61,y)],BLUE)
        c.box(f'score{j}.track',61,y-8,91,16,MIST)
        if scores[j]:
            c.box(f'score{j}.bar',61,y-8,91*scores[j],16,ORANGE if active else LINE).update(value=scores[j])
        c.chip(f'expert{j}',212,y,62,30,f'E{j+1}',TEAL if active else MUTED)
        if active:
            c.arrow(f'route{j}.in',[(154,y),(180,y)],ORANGE)
            w=scores[j]/total
            c.arrow(f'route{j}.out',[(244,y),(307,y),(338,90+(-10 if j==min(chosen) else 10))],
                    color,1.1+2*w)
            c.label(f'route{j}.weight',274,y-12,f'{w:.2f}',15,TEAL)
    c.op('combine',339,90,'+',TEAL)
    c.arrow('outflow',[(351,90),(373,90)])
    c.stack('result',375,65,14,45,TEAL,count=2,step=3)
    return c.scene


def neighborhood(features=((.8,.25,.5),(.3,.95,.1),(.55,.1,.9))):
    if len(features)!=3 or any(len(v)!=3 for v in features):
        raise ValueError('Expected three neighbors with three features each')
    c=schematic('neighborhood','Mean over the three highlighted one-hop neighbors. No self-loop or learned weighting.')
    pos=[(49,33),(127,58),(87,145),(25,108),(159,122),(135,20),(16,62)]
    for k,(a,b) in enumerate(((0,3),(0,5),(0,6),(1,5),(1,4),(2,3),(2,4),(3,6))):
        c.path(f'graph.context{k}',[pos[a],pos[b]],LINE,1.6)
    colors=[BLUE,TEAL,PLUM]
    for j,(x,y) in enumerate(pos):
        if j<3:
            l=hypot(x-79,y-87)
            c.arrow(f'graph.edge{j}',[(x,y),(79+14*(x-79)/l,87+14*(y-87)/l)],colors[j],2.1)
        c.dot(f'graph.node{j}',x,y,11 if j<3 else 6,colors[j] if j<3 else MIST,WHITE if j<3 else LINE,1.5)
        if j<3:
            c.label(f'graph.id{j}',x,y,j+1,14,WHITE,bold=True)
    c.dot('graph.target',79,87,11,tint(ORANGE,.18),ORANGE,2.4)
    for j,y in enumerate((40,90,140)):
        c.dot(f'input{j}.key',193,y,11,colors[j])
        c.label(f'input{j}.id',193,y,j+1,14,WHITE,bold=True)
        c.matrix(f'input{j}.channels',211,y-10,[features[j]],20,colors[j])
        c.arrow(f'reduce.in{j}',[(275,y),(294,y),(310,90+(j-1)*12)],MUTED)
    c.op('reduce',311,90,'μ',ORANGE,13)
    c.arrow('mean.out',[(324,90),(337,90)],ORANGE)
    c.matrix('mean',340,81,[[sum(v)/3 for v in zip(*features)]],18,ORANGE)
    return c.scene


def quantize(point=(.51,.38)):
    centers=[(.19,.72),(.69,.29),(.75,.82),(.29,.18)]
    if len(point)!=2 or any(not 0<=v<=1 for v in point):
        raise ValueError('Query must be a point on the unit square')
    d=[hypot(point[0]-x,point[1]-y) for x,y in centers]
    best=d.index(min(d))
    c=schematic('quantize','Nearest prototype by Euclidean distance. The diamond is the query, '
                f'the selected code is {best+1}. Ties use the first index.')
    c.path('axes',[(12,13),(12,164),(163,164)],LINE)
    def xy(p):
        return 30+116*p[0],143-116*p[1]
    q=xy(point)
    for j,p in enumerate(centers):
        color=ORANGE if j==best else BLUE
        x,y=xy(p)
        c.path(f'distance{j}',[q,(x,y)],color if j==best else LINE,2 if j==best else 1.2,dash=j!=best)
        c.dot(f'code{j}',x,y,10,color)
        c.label(f'code{j}.idx',x,y,j+1,14,WHITE,bold=True)
        c.label(f'row{j}',193,29+39*j,j+1,15,color,bold=j==best)
        c.box(f'row{j}.bg',210,22+39*j,94,14,MIST)
        if d[j]>1e-5:
            c.box(f'row{j}.d',210,22+39*j,94*d[j]/sqrt(2),14,color).update(value=d[j])
    x,y=q
    c.path('query',[(x,y-6),(x+6,y),(x,y+6),(x-6,y)],WHITE,1,fill=INK,closed=True)
    y=29+best*39
    c.box('choice',180,y-14,126,28,'none',ORANGE,1.8,4,role='correspondence')
    c.arrow('argmin',[(308,y),(322,y),(322,90),(343,90)],ORANGE)
    c.chip('index',368,90,41,42,str(best+1),ORANGE,22)
    return c.scene

def validity_gate(counts=(16,16,8,0), learned=(.8,.2,.8,.8)):
    """Four 4×4 neighborhoods. First compute a=mq, then show the actual mixture."""
    if len(counts)!=4 or len(learned)!=4 or any(type(k)!=int or not 0<=k<=16 for k in counts):
        raise ValueError('Provide four valid counts in 0..16 and four gate responses')
    if any(not 0<=v<=1 for v in learned):
        raise ValueError('Gate responses must be in [0, 1]')
    c=schematic('validity-gate','Navy sites are missing. The valid fraction m multiplies learned q. '
                'Blue and green spans are the RGB and depth shares, respectively. All four windows are illustrative.')
    for i,(n,q) in enumerate(zip(counts,learned)):
        x=97+84*i
        order=(0,1,4,8,5,12,9,6,2,13,10,3,14,7,11,15)
        for k in range(16):
            c.box(f'mask{i}.p{k}',x-24+12*(k%4),7+12*(k//4),11,11,
                  GOLD if k in order[:n] else INK).update(semantic_color=True)
        c.box(f'learned{i}.track',x-31,79,62,10,MIST)
        if q:
            c.box(f'learned{i}.amount',x-31,79,q*62,10,PLUM).update(value=q)
        a=n*q/16
        c.label(f'gate{i}',x,114,f'{a:.3g}',17,ORANGE,bold=True)
        if a<1:
            c.box(f'blend{i}.rgb',x-34,136,68*(1-a),22,BLUE).update(value=1-a)
        if a:
            c.box(f'blend{i}.depth',x-34+68*(1-a),136,a*68,22,'#42B7A0').update(value=a)
        c.path(f'mix{i}.base',[(x-34,163),(x+34,163)],LINE,1)
    for key,y,txt,color in [('mask',32,'M',INK),('gate',83,'q',PLUM),('a',114,'m × q',ORANGE),('mix',147,'f',TEAL)]:
        c.label('key.'+key,31,y,txt,17,color,math=True)
    return c.scene


def residual_fusion(rgb=(.3,.82,.5,.15), depth=(.9,.33,.1,.65), gate=.65):
    """A signed difference drives a gated residual. The bypass always carries RGB."""
    if not 0<=gate<=1 or len(rgb)!=4 or len(depth)!=4:
        raise ValueError('Use two four-channel features and one gate in [0, 1]')
    delta=[d-r for d,r in zip(depth,rgb)]
    out=[r+gate*e for r,e in zip(rgb,delta)]
    c=schematic('residual-fusion',f'f = r + a(d − r) with a = {gate:g}. Positive and negative differences '
                'extend above and below the same baseline. The bypass carries r when a is zero.')
    for key,y,ch,col in [('r',27,rgb,BLUE),('d',126,depth,TEAL)]:
        c.matrix(key,28,y-9,[ch],18,col)
        c.label(key+'.label',13,y,key,19,col,math=True)
    c.path('rgb.trunk',[(101,27),(322,27),(322,81)],BLUE,2,head=7)
    c.dot('rgb.fork',127,27,3,BLUE)
    c.arrow('rgb.negative',[(127,27),(127,114)],BLUE)
    c.arrow('depth.positive',[(101,126),(115,126)],TEAL)
    c.op('difference',127,126,'−')
    c.label('difference.name',194,77,'d − r',18,INK,math=True)
    c.path('difference.axis',[(151,126),(237,126)],MUTED,1.2)
    for j,v in enumerate(delta):
        if v:
            c.box(f'difference.c{j}',155+20*j,min(126,126-v*42),14,42*abs(v),
                  TEAL if v>0 else BLUE).update(value=v)
    c.arrow('difference.out',[(138,126),(150,126)],head=5)
    c.arrow('multiply.in',[(237,126),(258,126)])
    c.op('multiply',270,126,'×',ORANGE)
    c.chip('gate',270,64,64,27,f'{gate:.2g}',ORANGE,16)
    c.label('gate.symbol',221,54,'a',18,ORANGE,math=True)
    c.arrow('multiply.gate',[(270,78),(270,114)],ORANGE)
    c.arrow('correction',[(282,126),(322,126),(322,105)])
    c.op('add',322,93,'+')
    c.arrow('fusion',[(334,93),(364,93)])
    c.matrix('f',369,57,[[v] for v in out],18,PLUM)
    c.label('f.label',378,143,'f',19,PLUM,math=True)
    return c.scene


def opposed_loss():
    c=schematic('opposed-loss','Illustrative L1 = a r1 + (1−a) r and L2 = a r2 − (1−a) r. Both heads minimize '
                'their own objectives. Opposite signs of the same residual term make one decrease it and the other increase it.')
    weights=[exp(-i/12) for i in range(37)]
    c.path('schedule.axes',[(14,26),(14,144),(145,144)],MUTED,1.3,head=6)
    c.trace('schedule.own',14,29,121,115,weights,BLUE,2.6)
    c.trace('schedule.shared',14,29,121,115,[1-v for v in weights],ORANGE,2.6)
    c.label('schedule.a',100,103,'a',19,BLUE,math=True)
    c.label('schedule.other',110,19,'1 − a',17,ORANGE,math=True)
    c.label('schedule.time',81,161,'Epoch',15,MUTED)
    c.label('criteria',213,24,'Minimize',15,MUTED)
    c.label('effect',352,24,'Effect',15,MUTED)
    for j,(y,col) in enumerate(((60,BLUE),(122,TEAL))):
        idx='₁' if not j else '₂'
        c.label(f'head{j}',176,y,'D'+idx,19,col,math=True)
        c.box(f'own{j}',200,y-17,39,34,tint(BLUE,.12),BLUE,1,4)
        c.label(f'own{j}.error',219,y,'r'+idx,18,BLUE,math=True)
        c.label(f'sign{j}',252,y,'−' if j else '+',21,ORANGE,bold=True)
        c.box(f'shared{j}',265,y-17,34,34,tint(ORANGE,.12),ORANGE,1,4)
        c.label(f'shared{j}.r',282,y,'r',19,ORANGE,math=True)
        c.arrow(f'effect{j}',[(305,y),(327,y)],MUTED)
        c.label(f'change{j}',345,y,'r',20,ORANGE,math=True)
        dy=12 if not j else -12
        c.arrow(f'direction{j}',[(368,y-dy),(368,y+dy)],col,2.4,head=8)
    c.label('own.weight',219,155,'a',17,BLUE,math=True)
    c.label('shared.weight',282,155,'1 − a',17,ORANGE,math=True)
    return c.scene


def triplet_margin(positive=.35, negative=.52, margin=.36):
    """Triplet hinge. Illustrate the active interval or a zero loss on the same scale."""
    if not (0<positive<1 and 0<negative<=1 and 0<margin<=1-positive):
        raise ValueError('Use positive distances, d_neg ≤ 1 and d_pos + margin ≤ 1')
    loss=max(0,positive+margin-negative)
    c=schematic('triplet-margin',f'Triplet hinge max(0, d+ + margin − d−). Distances are {positive:g} '
                f'and {negative:g}, margin {margin:g}, active penalty {loss:.4g}.')
    x0=58
    xp=x0+positive*306
    xn=x0+negative*306
    xm=x0+(positive+margin)*306
    for y,col,name,end in [(49,TEAL,'d+',xp),(113,BLUE,'d−',xn)]:
        c.label('label'+name,x0-27,y,name,18,col,math=True)
        c.path('scale'+name,[(x0,y),(364,y)],LINE,1.2)
        c.path('value'+name,[(x0,y),(end,y)],col,6)
        c.dot('end'+name,end,y,6,col,WHITE,1)
    c.path('margin',[(xp,39),(xp,31),(xm,31),(xm,39)],PLUM,1.5)
    c.label('margin.m',(xp+xm)/2,16,'m',18,PLUM,math=True)
    c.path('cutoff',[(xm,42),(xm,132)],PLUM,1.6,dash=True)
    c.path('margin.span',[(xp,49),(xm,49)],PLUM,3,dash=True)
    if loss:
        c.box('gap',xn,86,xm-xn,17,tint(ORANGE,.25),role='penalty').update(value=loss)
        c.path('gap.bracket',[(xn,125),(xn,134),(xm,134),(xm,125)],ORANGE,1.6)
    c.label('penalty',max(80,min(315,(xn+xm)/2)),154,
            f'Loss  {loss:.3g}',16,ORANGE if loss else TEAL,bold=True)
    return c.scene


def error_focus(observed=(.31,.4,.34,.24,.3,.28,.33,.47,.91,.82),
                predicted=(.34,.39,.3,.28,.27,.3,.35,.4,.43,.39)):
    if len(observed)<2 or len(observed)!=len(predicted) or len(observed)>32:
        raise ValueError('Use 2 to 32 paired samples')
    c=schematic('error-focus','Two aligned traces for one channel. The band shows absolute residual, '
                'without a reduction over time. The entire aligned map feeds the next call.')
    residual=[abs(x-y) for x,y in zip(observed,predicted)]
    n=len(residual)
    step=260/n
    peak=residual.index(max(residual))
    if max(residual)>0:
        c.box('focus.band',peak*step+10,11,step,106,tint(ORANGE,.12))
    for i,(a,b) in enumerate(zip(observed,predicted)):
        px=10+step*(i+.5)
        if a!=b:
            c.path(f'gap.{i}',[(px,94-a*78),(px,94-b*78)],GOLD,3)
    c.trace('series',10+step/2,16,260-step,78,observed,INK,2.4)
    c.trace('prediction',10+step/2,16,260-step,78,predicted,BLUE,2.5,True)
    for i,v in enumerate(residual):
        c.box(f'error.t{i}',11+i*step,100,step-2,22,tint(ORANGE,.1+.9*v)).update(value=v)
    if max(residual)>0:
        c.box('peak',10+peak*step,99,step,24,'none',ORANGE,2,role='correspondence')
    c.arrow('feedback',[(270,111),(304,111),(304,66),(320,66)],ORANGE,2)
    c.label('feedback.name',287,129,'F',18,ORANGE,math=True)
    c.chip('encoder',355,66,64,42,'E',BLUE,21)
    for i,(name,col) in enumerate([('Input',INK),('Estimate',BLUE)]):
        x=20+125*i
        c.path(f'key{i}',[(x,151),(x+33,151)],col,2.3,dash=bool(i))
        c.label(f'key{i}.text',x+(61 if not i else 76),151,name,15,col)
    return c.scene


def gp_holdout(values=(.23,.18,.74,.39,.63), held=1, gamma=12):
    """Noise-free GP conditional with a squared exponential kernel and one excluded observation."""
    if len(values)!=5 or held not in (1,2,3) or not .5<=gamma<=80 or any(not 0<=v<=1 for v in values):
        raise ValueError('Use five unit-range samples, hold out an interior point and use 0.5 ≤ gamma ≤ 80')
    times=[0,.25,.5,.75,1]
    idx=[i for i in range(5) if i!=held]
    def cov(x,y):
        return exp(-gamma*(x-y)**2)
    # Cholesky factor and triangular solves for the four conditioning sites.
    def dot(a,b):
        return sum(u*v for u,v in zip(a,b))
    L=[]
    for i in idx:
        row=[]
        for j,prev in enumerate(L):
            row.append((cov(times[i],times[idx[j]])-dot(row,prev))/prev[-1])
        L.append(row+[sqrt(1-dot(row,row))])
    def whiten(rhs):
        z=[]
        for row,value in zip(L,rhs):
            z.append((value-dot(row,z))/row[-1])
        return z
    target=whiten([values[i] for i in idx])
    def posterior(t):
        q=whiten([cov(t,times[i]) for i in idx])
        return dot(q,target),sqrt(max(0,1-dot(q,q)))
    domain=[i/100 for i in range(101)]
    mean,sd=zip(*map(posterior,domain))
    lo=min(*values,min(v-d for v,d in zip(mean,sd)))
    hi=max(*values,max(v+d for v,d in zip(mean,sd)))
    def xy(t,v):
        return (18+t*361,125-105*(v-lo)/(hi-lo))
    c=schematic('gp-holdout',f'One coordinate, unit prior variance, kernel exp(−{gamma:g} Δt²), '
                f't in [0, 1]. The orange value at time {held+1} is held out. The ribbon is ±1 conditional standard deviation.')
    for j,t in enumerate(times):
        xx=xy(t,0)[0]
        c.path(f'time{j}',[(xx,13),(xx,137)],LINE,1,dash=True)
        c.label(f'id{j}',xx,155,j+1,15,ORANGE if j==held else MUTED,bold=j==held)
    band=[xy(t,v+d) for t,v,d in zip(domain,mean,sd)]+[xy(t,v-d) for t,v,d in zip(domain,mean,sd)][::-1]
    c.path('uncertainty',band,'none',0,fill='#C5EDE3',closed=True,role='uncertainty')
    c.path('mean',[xy(t,v) for t,v in zip(domain,mean)],TEAL,2.5)
    for j in idx:
        c.dot(f'known{j}',*xy(times[j],values[j]),5.6,BLUE,WHITE,1.2)
    a,b=xy(times[held],values[held])
    x,y=xy(times[held],mean[25*held])
    c.path('gap',[(a,b),(x,y)],ORANGE,1.7,dash=True)
    c.dot('held',a,b,5.8,ORANGE,WHITE,1.2)
    c.dot('proxy',x,y,6,WHITE,TEAL,2.5).update(value=mean[25*held])
    c.label('proxy.label',x-20,y-7,'μ',19,TEAL,math=True)
    return c.scene


def temporal_messages(sources=(1,3)):
    """Two observed times and five targets. Distinguish local from cross-time paths."""
    if len(sources)!=2 or len(set(sources))!=2 or any(k not in range(5) for k in sources):
        raise ValueError('Use two distinct source indices in 0..4')
    c=schematic('temporal-messages','Two observed times, each with one local gradient (orange) and four '
                'cross-time messages (purple). Unobserved targets receive only remote terms.')
    for r,k in enumerate(sources):
        sign=1 if r==0 else -1
        y=20 if r==0 else 160
        x=40+k*80
        for j in range(5):
            tx=40+j*80
            if j==k:
                c.arrow(f'source{r}.direct',[(x,y+12*sign),(x,90-21*sign)],ORANGE,2.5)
            else:
                pts=[]
                for i in range(25):
                    t=i/24
                    pts.append((x+(tx-x)*(2*t-t*t), y+sign*49*(.18*t+.82*t*t)))
                c.arrow(f'source{r}.to{j}',pts,PLUM,1.55,dash=True)
        c.chip(f'obs{r}',x,y,54,24,'y'+('₁₂₃₄₅'[k]),ORANGE,16)
    for j in range(5):
        x=40+j*80
        c.box(f'target{j}',x-21,72,42,36,tint(BLUE,.1),BLUE,1.3,5,'target')
        c.label(f'time{j}',x,90,'t'+('₁₂₃₄₅'[j]),19,BLUE,math=True)
    return c.scene


def field_query(angle=.38):
    """Same normalized scalar field in both views, with sample locations preserved."""
    c=schematic('field-query','Sparse scalar values over a continuous two-lobe field. Dots and crosses '
                'denote identical sites. Contours are nested levels, not measured reconstruction quality.')
    def rotate(u,v):
        return (u*cos(angle)-v*sin(angle),u*sin(angle)+v*cos(angle))
    sites=[(-.72,.1),(-.38,-.15),(-.25,.02),(.08,.39),(.33,-.1),(.55,.14),(.71,-.17)]
    for x,key in [(78,'measure'),(322,'field')]:
        c.box(key+'.frame',x-71,16,142,142,'#F6F9FB',LINE,1.1,3)
        for j in range(1,4):
            v=(j-2)*35
            c.path(f'{key}.v{j}',[(x+v,17),(x+v,157)],'#DFE9EE',.75)
            c.path(f'{key}.h{j}',[(x-70,87+v),(x+70,87+v)],'#DFE9EE',.75)
    for sign,col in [(-1,BLUE),(1,ORANGE)]:
        for layer in range(12):
            f=1-layer*.075
            pts=[]
            for i in range(52):
                a=i*pi/26
                u,v=rotate(sign*.445+.411*f*cos(a),.63*f*sin(a))
                pts.append((322+69*u,87+69*v))
            c.path(f'field.lobe{sign}.{layer}',pts,'none',0,fill=tint(col,.065+.084*layer),closed=True,role='contour')
    for i,(u,v) in enumerate(sites):
        px,py=rotate(u,v)
        radius=hypot((abs(u)-.445)/.411,v/.63)
        f=max((.065+.084*layer for layer in range(12) if radius<=1-layer*.075),default=0)
        x,y=78+69*px,87+69*py
        c.dot(f'measure.p{i}',x,y,5.5,tint(BLUE if u<0 else ORANGE,f),INK,.9)
        c.dot(f'field.ring{i}',x+244,y,4.3,'none',WHITE,1.5)
        for j,dx in enumerate((3,-3)):
            c.path(f'field.p{i}.{j}',[(x+244-dx,y-3),(x+244+dx,y+3)],INK,1.1)
    c.arrow('evaluate',[(157,87),(242,87)])
    c.label('query',200,67,'f (x, y)',17,INK,math=True)
    return c.scene




def _original_canvas(c):
    """Keep the original four public view boxes and aspect ratios for existing layouts."""
    from place_component import transform_object
    return {**c.scene, 'width':620, 'height':300,
            'objects':[transform_object(o,0,10.5,1.55) for o in c.scene['objects']]}


def _vector(c, key, x, y, data, color):
    c.box(key,x,y,84,21,'none',role='vector')
    for i,v in enumerate(data):
        c.box(f'{key}.slot-{i+1}',x+21*i+1,y+1,19,19,tint(color,.08+.92*v)).update(value=v,semantic_color=True)


def overview_detail(values=(.15,.92,.55,.74)):
    if len(values)!=4 or any(not 0<=v<=1 for v in values):
        raise ValueError('Use four unit-range input values')
    c=schematic('overview-detail','Same SiLU call at two scales. The dashed guides link views. '
                'A sigmoid gate multiplies the unchanged input elementwise. Output cells use the input scale.')
    a=[1/(1+exp(-v)) for v in values]
    y=[v*w for v,w in zip(values,a)]
    c.box('detail.container',151,5,244,170,'#F5F9FC',LINE,1.25,8,'scope')
    for key,y1,y2 in [('upper',71,7),('lower',109,173)]:
        c.path('correspondence.'+key,[(116,y1),(155,y2)],MUTED,1.2,dash=True,role='correspondence')
    _vector(c,'overview.input',28,10,values,BLUE)
    _vector(c,'overview.output',28,149,y,TEAL)
    c.label('overview.input.label',14,20,'x',18,BLUE,math=True)
    c.label('overview.output.label',14,159,'y',18,TEAL,math=True)
    c.chip('overview.update',70,90,92,38,'SiLU',BLUE,18)
    c.link('overview.input-to-update','overview.input','bottom','overview.update','top')
    c.link('overview.update-to-output','overview.update','bottom','overview.output','top')
    _vector(c,'detail.read',165,14,values,BLUE)
    _vector(c,'detail.write',165,145,y,TEAL)
    c.op('detail.transform',207,115,'×',TEAL)
    c.link('detail.transform.entrance','detail.read','bottom','detail.transform','top',color=BLUE)
    c.link('detail.write.entrance','detail.transform','bottom','detail.write','top',color=TEAL)
    c.dot('detail.fork',207,51,3.2,BLUE)
    c.arrow('detail.copy',[(207,51),(285,51)],BLUE)
    c.box('detail.gate',287,27,80,48,tint(PLUM,.085),PLUM,1,5,'gate')
    c.trace('detail.sigmoid',296,34,62,34,[1/(1+exp(5-i*.25)) for i in range(41)],PLUM,2.5)
    c.label('detail.sigma',273,34,'σ',19,PLUM,math=True)
    _vector(c,'detail.weights',285,104.5,a,PLUM)
    c.link('detail.activate','detail.gate','bottom','detail.weights','top',color=PLUM)
    c.link('detail.gate-input','detail.weights','left','detail.transform','right',color=PLUM)
    return _original_canvas(c)


def aligned_replacement(column=1, candidate=(.95,.26,.64)):
    if column not in range(3) or len(candidate)!=3 or any(not 0<=v<=1 for v in candidate):
        raise ValueError('Choose column 0..2 and supply three normalized values')
    c=schematic('aligned-replacement',f'Only column {column+1} is overwritten, preserving row identity. '
                'Other entries stay fixed. The orange outline identifies the destination.')
    base=[[.26,.17,.53],[.98,.57,.84],[.39,.92,.14]]
    for key,x,label in [('before',9,'X'),('after',292,'X′')]:
        c.label(key+'.title',x+49.5,17,label,18,BLUE,math=True)
        c.box(key+'.grid',x,42,99,99,'none',role='matrix')
        for j in range(3):
            for i in range(3):
                updated=key=='after' and j==column
                v=candidate[i] if updated else base[i][j]
                c.box(f'{key}.row-{i+1}.col-{j+1}',x+33*j+1,43+i*33,31,31,
                      tint(ORANGE if updated else BLUE,.1+.9*v)).update(value=v,semantic_color=True)
            c.label(f'{key}.index-{j+1}',x+33*j+16.5,160,j+1,15,ORANGE if j==column else MUTED,bold=j==column)
        c.box(key+'.selected-column',x+33*column,42,33,99,'none',ORANGE,2.4,role='correspondence')
    c.box('candidate.column',190,3,20,60,'none',role='vector')
    for i,v in enumerate(candidate):
        c.box(f'candidate.row-{i+1}',191,4+i*20,18,18,tint(ORANGE,.1+.9*v)).update(value=v,semantic_color=True)
    c.label('candidate.label',222,32,'v',18,ORANGE,math=True)
    c.chip('operation.replace',200,91.5,86,31,f'Write {column+1}',ORANGE,16)
    c.link('operation.original-to-replace','before.grid','right','operation.replace','left')
    c.link('operation.candidate-to-replace','candidate.column','bottom','operation.replace','top',color=ORANGE,head=6)
    c.link('operation.replace-to-result','operation.replace','right','after.grid','left')
    return _original_canvas(c)


def weighted_update(weight=.6, current=(.8,.32,.68,.12), candidate=(.23,.96,.37,.74)):
    if not 0<=weight<=1 or len(current)!=4 or len(candidate)!=4 or any(not 0<=v<=1 for v in (*current,*candidate)):
        raise ValueError('Expected two four-channel vectors and a mixing weight, all in [0, 1]')
    c=schematic('weighted-update',f'Two-input update y = λx + (1−λ)c with λ = {weight:g}. '
                'Each stack shows the two weighted contributions on the same scale as the inputs.')
    for key,sym,col,data,y,coeff,yw,tag in [('current','x',BLUE,current,38,weight,69,'λ'),
                                            ('candidate','c',TEAL,candidate,142,1-weight,111,'1 − λ')]:
        c.label(f'input.{key}.label',12,y,sym,19,col,math=True)
        c.box('input.'+key,27,y-25,80,50,'none',role='vector')
        for j,v in enumerate(data):
            if v:
                c.box(f'input.{key}.slot-{j+1}',29+20*j,y+25-50*v,15,50*v,col).update(value=v)
        c.path('input.'+key+'.axis',[(26,y+25),(107,y+25)],MUTED,1.2)
        c.op('update.scale-'+key,188,y,'×',col)
        c.label('update.'+key+'-coefficient',81,yw+(-7 if y>90 else 7),tag,16,col,math=True)
        c.chip('update.'+key+'-weight',139,yw,51,25,f'{coeff:.3g}',col,16)
    c.op('update.sum',255,90,'+')
    c.box('output.result',304,65,86,50,'none',role='vector')
    for j,(u,v) in enumerate(zip(current,candidate)):
        low=weight*u
        high=(1-weight)*v
        if low:
            c.box(f'output.result.slot-{j+1}',307+21*j,115-low*50,16,low*50,BLUE).update(value=low)
        if high:
            c.box(f'output.result.top-{j+1}',307+21*j,115-(high+low)*50,16,high*50,TEAL).update(value=high)
    c.path('output.axis',[(304,115),(390,115)],MUTED,1.3)
    c.label('output.result.label',347,136,'y',20,INK,math=True)
    for i,(key,col,y,yw) in enumerate([('current',BLUE,38,69),('candidate',TEAL,142,111)]):
        dest='second' if i else 'first'
        label='complement' if i else 'lambda'
        c.link(f'update.{key}-to-{dest}-lane','input.'+key,'right','update.scale-'+key,'left',color=col)
        c.link(f'update.{label}-to-{key}-scale','update.'+key+'-weight','right','update.scale-'+key,
               'top' if i else 'bottom',[(188,yw)],color=col,dash=True,head=6)
        c.link(f'update.scaled-{key}-to-sum','update.scale-'+key,'right','update.sum',
               'bottom' if i else 'top',[(255,y)],color=col)
    c.link('update.sum-to-result','update.sum','right','output.result','left')
    return _original_canvas(c)


def temporal_writeback():
    c=schematic('temporal-writeback','At t the update reads three previous slots and produces a token. '
                'Append the token to the history before the next call at t+1. A dashed slot denotes available space.')
    memory=[(.15,.64,.44),(.92,.47,.15),(.56,.18,.82),(.97,.32,.69)]
    def token(key,x,y,j):
        col=ORANGE if j==3 else BLUE
        c.box(key,x,y,24,36,WHITE,col,1.2,3,'token')
        for k,v in enumerate(memory[j]):
            c.box(f'{key}.c{k}',x+3,y+3+10*k,18,9,tint(col,v)).update(semantic_color=True,value=v)
    for i,(key,x) in enumerate([('current',9),('next',271)]):
        mid=x+60
        c.label(key+'.time',mid,14,'t + 1' if i else 't',18,INK,math=True)
        c.chip(key+'.update',mid,51,92,35,'Update',TEAL,16)
        c.box(key+'.history',x,119,120,36,'none',role='history')
        for j in range(4):
            slot=x+j*32
            if i or j<3:
                token(f'{key}.history.slot-{j+1}',slot,119,j)
            else:
                c.box('current.empty',slot,119,24,36,MIST,LINE,1.2,3,'available').update(dashed=True)
        c.link(key+'.history-to-update',key+'.history','top',key+'.update','bottom',color=BLUE)
    token('advance.new-state',188,33,3)
    c.chip('advance.append',200,137,85,32,'Append',ORANGE,16)
    c.link('advance.update-to-new-state','current.update','right','advance.new-state','left',color=ORANGE)
    c.link('advance.new-state-to-append','advance.new-state','bottom','advance.append','top',color=ORANGE)
    c.link('advance.history-to-append','current.history','right','advance.append','left')
    c.link('advance.append-to-next-history','advance.append','right','next.history','left')
    return _original_canvas(c)


RECIPES = (patch_order, local_filter, scale_pyramid, skip_fusion,
           masked_attention, expert_routing, neighborhood, quantize,
           validity_gate, residual_fusion, opposed_loss, triplet_margin,
           error_focus, gp_holdout, temporal_messages, field_query,
           overview_detail, aligned_replacement, weighted_update, temporal_writeback)
