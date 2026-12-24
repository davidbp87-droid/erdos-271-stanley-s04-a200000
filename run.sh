#!/bin/sh
# Clean-copy checks: build, regenerate prefix to K=20000, compare hash with
# Erdős Problem a Day report, certificate-verify it, oracle cross-check,
# negative controls, and certificate-verify the shipped K=200000 data file.
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -o gen_bit gen_bit.c
gcc -O3 -march=native -o verify verify.c
nice -n 10 ./gen_bit 20000 20000000 /tmp/seq20000_check.bin
python3 - <<'PY'
import struct,hashlib
a=struct.unpack('<20001I',open('/tmp/seq20000_check.bin','rb').read())
h=hashlib.sha256(b''.join(struct.pack('<Q',x) for x in a)).hexdigest()
assert h=='845d8b86c929fdeaa48d439f9f8db717cc572de98796d9b3b001d8615f2d7923', h
assert a[1999]==259183 and a[2000]==262751 and a[20000]==14757568
print('prefix hash matches Erdős Problem a Day report/271')
PY
head -c 8004 /tmp/seq20000_check.bin > /tmp/seq2000_check.bin
cp /tmp/seq2000_check.bin seq2000.bin
nice -n 10 ./verify /tmp/seq20000_check.bin
nice -n 10 python3 oracle.py 2000
nice -n 10 python3 negative_controls.py
nice -n 10 ./verify data/seq200000.bin
python3 analyze.py data/seq200000.bin > /tmp/analysis_check.json
diff /tmp/analysis_check.json logs/analysis.json && echo "analysis reproduces"
echo "ALL CHECKS PASS"
