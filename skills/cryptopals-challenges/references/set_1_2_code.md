# Cryptopals Reference: Detailed Attack Code

## Challenge 12: Byte-at-a-Time ECB Decryption — Complete Implementation

```python
def byte_at_a_time_ecb(oracle, block_size=16):
    """Decrypt unknown suffix appended by oracle, one byte at a time."""
    ct_len = len(oracle(b""))
    recovered = b""
    
    for i in range(ct_len):
        pad_len = (block_size - 1 - (i % block_size)) % block_size
        target_block = (pad_len + i) // block_size
        target_ct = oracle(b"A" * pad_len)[target_block*block_size : (target_block+1)*block_size]
        found = False
        for byte in range(256):
            test_input = b"A" * pad_len + recovered + bytes([byte])
            test_ct = oracle(test_input)[target_block*block_size : (target_block+1)*block_size]
            if test_ct == target_ct:
                recovered += bytes([byte])
                found = True
                break
        if not found:
            break
    try:
        pad_len = recovered[-1]
        if 1 <= pad_len <= block_size and recovered[-pad_len:] == bytes([pad_len]) * pad_len:
            recovered = recovered[:-pad_len]
    except:
        pass
    return recovered
```

**Verification:** Decrypted string starts with `Rollin' in my 5.0`, 202 bytes total.

## Challenge 13: ECB Cut-and-Paste — Complete Implementation

```python
KEY = os.urandom(16)

def profile_for(email):
    email = email.replace("&", "").replace("=", "")
    return f"email={email}&uid=10&role=user"

def enc(email):
    return AES.new(KEY, AES.MODE_ECB).encrypt(pad(profile_for(email).encode(), 16))

def dec(ct):
    pt = unpad(AES.new(KEY, AES.MODE_ECB).decrypt(ct), 16).decode()
    return dict(p.split("=", 1) for p in pt.split("&"))

# Alignment: email_len=13 puts "=" of "role=" at position 31 (end of block 1)
# Block 2 (32-47): "user" + padding ← replace this
ct_normal = enc("A" * 13)
prefix = ct_normal[:32]  # blocks 0-1 ending with "&role="

# Admin block: block 1 of encryption of email="A"*10+"admin"+"\x0b"*11
ct_admin = enc("A" * 10 + "admin" + "\x0b" * 11)
admin_block = ct_admin[16:32]

# Forge: replace block 2 with admin_block
forged_ct = prefix + admin_block
result = dec(forged_ct)
# result["role"] == "admin" ✓
```

**Critical:** email_len=13 required. email_len=12 produces "uadmin" (leak from "user").

## Challenge 16: CBC Bitflipping — Method

```python
# P[i] = D_k(C[i]) XOR C[i-1]
# To change P[i] from X to Y: C[i-1][j] ^= X[j] ^ Y[j]
def cbc_bitflip(ct, iv, target_block, old_bytes, new_bytes):
    bs = 16
    blocks = [iv] + [ct[i:i+bs] for i in range(0, len(ct), bs)]
    bl = bytearray(blocks[target_block])
    for j in range(len(old_bytes)):
        bl[j] ^= old_bytes[j] ^ new_bytes[j]
    blocks[target_block] = bytes(bl)
    return b"".join(blocks[1:])
```
