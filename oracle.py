# Definition-level candidate oracle (independent of marking generator):
# c is rejected iff exists earlier y with 2y-c in the set.
import struct, sys
K=int(sys.argv[1]) if len(sys.argv)>1 else 2000
seq=[0,4]; seen={0,4}
while len(seq)<=K:
    c=seq[-1]+1
    while True:
        bad=False
        for y in reversed(seq):
            x=2*y-c
            if x<0: break
            if x in seen: bad=True; break
        if not bad: break
        c+=1
    seq.append(c); seen.add(c)
ref=list(struct.unpack('<%dI'%(K+1),open('seq2000.bin','rb').read()[:4*(K+1)])) if K<=2000 else None
print('oracle a_%d=%d'%(K,seq[K]))
if ref is not None:
    assert seq==ref, 'MISMATCH vs marking generator'
    print('ORACLE MATCHES marking generator to K=%d'%K)
