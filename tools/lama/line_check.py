"""Pre-flight check of a Lama line BEFORE any Flow credit is spent (Shady, 23 Dec 2026: «راجع الاسكريبت مليون مرة»).
usage: python3 tools/lama/line_check.py "<line exactly as it will be pasted in the prompt, with tashkeel>"
Exit 1 = do not generate. Rules come from real failures:
 - شركتك said sharkatak twice (22 Dec, 23 Dec) -> banned word, rewrite the line.
 - مَقَرِّكُم (kasra under rr) was spoken maqarrikum (23 Dec) -> no formal case endings: no kasra/damma/fatha
   or tanween on the letter right before an attached pronoun (ك كم كن ه ها هم نا ني), no tanween anywhere.
 - every shadda that is spoken must be written; a word with shadda + pronoun suffix gets sukun or nothing before the suffix."""
import sys, re
line = sys.argv[1]
BANNED = {'شركتك': 'said sharkatak twice; use مقرّكم / عندكم / جهتك instead',
          'شركتكم': 'same risk as شركتك', 'ورشة': 'never workshop, always مصنع'}
FATHA, DAMMA, KASRA = '\u064E', '\u064F', '\u0650'
TANWEEN = '\u064B\u064C\u064D'
# suffix -> vowels that are formal case endings on the letter before it (spoken Saudi has none there;
# before ك the a of -ak is real dialect, so only kasra/damma are flagged there)
SUFFIXES = [('كم', FATHA+DAMMA+KASRA), ('كن', FATHA+DAMMA+KASRA), ('هم', FATHA+DAMMA+KASRA),
            ('ها', DAMMA+KASRA), ('نا', DAMMA+KASRA), ('ك', DAMMA+KASRA)]
bad = []
plain = lambda w: re.sub(r'[\u064B-\u0652\u0640]', '', w)
for w in re.findall(r'[\u0621-\u0652\u0640]+', line):
    p = plain(w)
    if p in BANNED: bad.append(f'{w}: banned - {BANNED[p]}')
    if any(t in w for t in TANWEEN): bad.append(f'{w}: tanween (formal ending) - remove it')
    units = re.findall(r'([\u0621-\u064A])([\u064B-\u0652\u0640]*)', w)   # (letter, marks)
    for suf, wrong in SUFFIXES:
        if p.endswith(suf) and len(p) >= len(suf) + 3:
            letter, marks = units[len(units) - len(suf) - 1]
            hit = [m for m in marks if m in wrong]
            if hit:
                bad.append(f'{w}: vowel under/over «{letter}» before the suffix «{suf}» is a formal case ending - '
                           f'Flow says it (مَقَرِّكُم was spoken maqarrikum). Write sukun or nothing there')
            break
for b in bad: print('FAIL', b)
print('OK - line can be generated' if not bad else f'{len(bad)} problem(s): rewrite before spending credits')
sys.exit(1 if bad else 0)
