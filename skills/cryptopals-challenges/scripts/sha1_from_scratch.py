#!/usr/bin/env python3
"""Pure Python SHA-1 for Cryptopals. Usage: python3 sha1_from_scratch.py --verify"""
import sys, struct, hashlib

def left_rotate(n, b): return ((n << b) | (n >> (32 - b))) & 0xFFFFFFFF

def sha1_pad(msg, total_len=None):
    tl = total_len or len(msg)
    pad = b'\x80'
    while (tl + len(pad)) % 64 != 56: pad += b'\x00'
    return pad + struct.pack('>Q', tl * 8)

def sha1_raw(msg, h=None, msg_len=None):
    if h is None: h = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]
    ml = msg_len or len(msg)
    padded = msg + sha1_pad(msg, ml)
    while len(padded) % 64 != 0: padded += b'\x00'
    for cs in range(0, len(padded), 64):
        w = list(struct.unpack('>16I', padded[cs:cs+64]))
        for i in range(16, 80): w.append(left_rotate(w[i-3]^w[i-8]^w[i-14]^w[i-16], 1))
        a,b,c,d,e = h
        for i in range(80):
            if i<20: f=(b&c)|((~b)&d); k=0x5A827999
            elif i<40: f=b^c^d; k=0x6ED9EBA1
            elif i<60: f=(b&c)|(b&d)|(c&d); k=0x8F1BBCDC
            else: f=b^c^d; k=0xCA62C1D6
            temp = (left_rotate(a,5)+f+e+k+w[i]) & 0xFFFFFFFF
            e,d,c,b,a = d,c,left_rotate(b,30),a,temp
        h = [(h[0]+a)&0xFFFFFFFF,(h[1]+b)&0xFFFFFFFF,(h[2]+c)&0xFFFFFFFF,(h[3]+d)&0xFFFFFFFF,(h[4]+e)&0xFFFFFFFF]
    return struct.pack('>5I', *h)

if __name__=='__main__':
    if '--verify' in sys.argv:
        for msg in [b'', b'a', b'abc']:
            exp = hashlib.sha1(msg).digest()
            act = sha1_raw(msg)
            print(f"SHA-1({msg[:20]}): {'PASS' if exp==act else 'FAIL'}")
    else:
        msg = sys.stdin.buffer.read().rstrip(b'\n')
        sys.stdout.buffer.write(sha1_raw(msg))
