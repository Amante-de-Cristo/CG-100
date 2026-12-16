_c = {}

def sh(s, k):
    r = ""
    for ch in s:
        o = ord(ch)
        if 97 <= o <= 122:
            ch = chr((o - 97 + k) % 26 + 97)
        elif 65 <= o <= 90:
            ch = chr((o - 65 + k) % 26 + 65)
        elif 48 <= o <= 57:
            ch = chr((o - 48 + k) % 10 + 48)
        r += ch
    return r

def dec(s):
    if s not in _c:
        _c[s] = sh(s, 2)
    return _c[s]
