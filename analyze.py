import struct, math, sys, hashlib, json
path=sys.argv[1]
data=open(path,'rb').read()
a=list(struct.unpack('<%dI'%(len(data)//4),data))
K=len(a)-1
def q(j): return a[j]*math.log(j)/(j*j)
out={}
out['K']=K; out['a_K']=a[K]
out['sha256_le32']=hashlib.sha256(data).hexdigest()
out['sha256_le64']=hashlib.sha256(b''.join(struct.pack('<Q',x) for x in a)).hexdigest()
if K>=20000:
    out['sha256_le64_prefix20000']=hashlib.sha256(b''.join(struct.pack('<Q',x) for x in a[:20001])).hexdigest()
out['checkpoints']={str(j):[a[j],q(j)] for j in range(10000,K+1,10000)}
# q extrema over ranges
for lo in [100,1000,10000,20001]:
    if lo<=K:
        seg=[(q(j),j) for j in range(lo,K+1)]
        mn=min(seg); mx=max(seg)
        out[f'q_range_{lo}_{K}']={'min':mn[0],'argmin':mn[1],'a_argmin':a[mn[1]],
                                  'max':mx[0],'argmax':mx[1],'a_argmax':a[mx[1]]}
# dyadic blocks
blocks=[]
m=10
while (1<<m)<=K:
    lo=1<<m; hi=min(1<<(m+1),K+1)
    seg=[(q(j),j) for j in range(lo,hi)]
    mn=min(seg); mx=max(seg)
    blocks.append({'block':[lo,hi-1],'qmin':mn[0],'argmin':mn[1],'qmax':mx[0],'argmax':mx[1]})
    m+=1
out['dyadic_blocks']=blocks
# running record lows/highs of q from j=1000
rec_lo=[]; cur=1e9
for j in range(1000,K+1):
    v=q(j)
    if v<cur: cur=v; rec_lo.append([j,a[j],v])
out['q_record_lows_from1000']=rec_lo
rec_hi=[]; cur=0
for j in range(1000,K+1):
    v=q(j)
    if v>cur: cur=v; rec_hi.append([j,a[j],v])
out['q_record_highs_from1000']=rec_hi
# Sothanaphan coordinates y=log q; his lines y=-0.64 (upper), y=-0.1*log k-0.14 (lower), k<=20000
if K>20000:
    seg=[(math.log(q(j)),j) for j in range(20001,K+1)]
    out['y_range_20001_K']={'min':min(seg)[0],'argmin':min(seg)[1],'max':max(seg)[0],'argmax':max(seg)[1]}
    out['y_below_lower_line_count']=sum(1 for y,j in seg if y < -0.1*math.log(j)-0.14)
    out['y_above_upper_line_count']=sum(1 for y,j in seg if y > -0.64)
# local exponent alpha over multiplicative windows at checkpoints: log(a_{2j}/a_j)/log2
out['doubling_exponent']={str(j):math.log(a[2*j]/a[j])/math.log(2) for j in [1000,5000,10000,20000,50000,100000] if 2*j<=K}
# max gap
gaps=[(a[j+1]-a[j],j) for j in range(K)]
out['max_gap']={'gap':max(gaps)[0],'after_j':max(gaps)[1],'a_j':a[max(gaps)[1]]}
print(json.dumps(out,indent=1))
