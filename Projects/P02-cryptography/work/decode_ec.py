"""Decode the CY2550 Project 2 extra-credit cipher.

Chain (decode order):
  1. Combining marks -> Morse: U+030C caron = '.', U+032F inverted breve below = '-',
     U+032E breve below = separator (one = letter gap, two = word gap).
     The base letters A/a carry no information.
  2. Morse code -> letters.
  3. Vigenere decrypt, key RICK (key advances on letters only, spaces skipped).
Usage: python3 decode_ec.py OUTFILE [INFILE]   (INFILE defaults to ec_cipher.txt next to this script)
"""
import sys, unicodedata

import os
DEFAULT_IN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ec_cipher.txt")
MARK = {'\u030c': '.', '\u032f': '-', '\u032e': ' '}
MORSE = {'.-':'A','-...':'B','-.-.':'C','-..':'D','.':'E','..-.':'F','--.':'G','....':'H','..':'I','.---':'J','-.-':'K','.-..':'L','--':'M','-.':'N','---':'O','.--.':'P','--.-':'Q','.-.':'R','...':'S','-':'T','..-':'U','...-':'V','.--':'W','-..-':'X','-.--':'Y','--..':'Z'}

def decode(text, key='RICK'):
    text = unicodedata.normalize('NFD', text)
    morse = ''.join(MARK[c] for c in text if c in MARK)
    words = []
    for w in morse.split('  '):
        words.append(''.join(MORSE.get(code, '?') for code in w.split(' ') if code))
    out, i = [], 0
    for ch in ' '.join(w for w in words if w):
        if 'A' <= ch <= 'Z':
            ch = chr((ord(ch) - ord(key[i % len(key)])) % 26 + 65); i += 1
        out.append(ch)
    return morse, ''.join(out)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('usage: decode_ec.py OUTFILE [INFILE]')
    src = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_IN
    morse, plain = decode(open(src, encoding='utf-8').read())
    open(sys.argv[1], 'w', encoding='utf-8').write(plain + '\n')
    print(f'ok: {len(plain.split())} words, {plain.count("?")} unknown Morse codes -> {sys.argv[1]}')
