import struct, subprocess, sys
a=list(struct.unpack('<2001I',open('seq2000.bin','rb').read()))
def run(seq,name):
    open('mut.bin','wb').write(struct.pack('<%dI'%len(seq),*seq))
    r=subprocess.run(['./verify','mut.bin'],capture_output=True,text=True)
    print(name,'exit',r.returncode,(r.stderr.strip().splitlines() or [''])[-1])
    return r.returncode
ok=run(a,'original (expect PASS)')
m=a.copy(); m[1000]+=1; r1=run(m,'a_1000 += 1 (expect FAIL)')
m=a.copy(); m[1000]-=1; r2=run(m,'a_1000 -= 1 (expect FAIL)')
m=a.copy(); del m[1000]; r3=run(m,'delete a_1000 (expect FAIL)')
m=a.copy(); m[1500]=m[1499]+1; r4=run(m,'a_1500 := a_1499+1 (expect FAIL)')
m=a.copy(); m[1]=5; r5=run(m,'seed a_1=5 (expect FAIL)')
m=a.copy(); m[2000]+=2; r6=run(m,'a_2000 += 2 (expect FAIL)')
assert ok==0 and all(r!=0 for r in [r1,r2,r3,r4,r5,r6]), 'negative control failure'
print('NEGATIVE CONTROLS PASS')
