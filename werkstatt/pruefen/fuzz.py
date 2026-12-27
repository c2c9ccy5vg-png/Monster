"""Baut aus einer Spieldatei eine Testkopie ohne Wartezeiten. fuzz.py quelle ziel"""
import sys,subprocess
d=open(sys.argv[1],encoding='utf-8').read()
def e(a,b):
    global d
    assert d.count(a)==1,(d.count(a),a[:70]); d=d.replace(a,b)
e("const wait=ms=>new Promise(r=>setTimeout(r,ms));","const wait=ms=>Promise.resolve();")
e("function readPause(extra){","function readPause(extra){return Promise.resolve();")
e("function hpSettled(){","function hpSettled(){return Promise.resolve();")
e("function xpSettled(){","function xpSettled(){return Promise.resolve();")
open('/tmp/fz.html','w',encoding='utf-8').write(d); subprocess.run(['python3','haken_alle.py','/tmp/fz.html',sys.argv[2]],check=True)
