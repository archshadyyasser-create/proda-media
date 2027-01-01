"""Pre-flight check of a Lama line BEFORE any Flow credit is spent (Shady, 23 Dec 2026: «راجع الاسكريبت مليون مرة»).
usage: python3 tools/lama/line_check.py "<line exactly as it will be pasted in the prompt, with tashkeel>"
Exit 1 = do not generate. Rules come from real failures:
 - شركتك said sharkatak twice (22 Dec, 23 Dec) -> banned word, rewrite the line.
 - مَقَرِّكُم (kasra under rr) was spoken maqarrikum (23 Dec) -> no formal case endings: no kasra/damma/fatha
   or tanween on the letter right before an attached pronoun (ك كم كن ه ها هم نا ني), no tanween anywhere.
 - every shadda that is spoken must be written; a word with shadda + pronoun suffix gets sukun or nothing before the suffix.
 - 26 Dec: the -ah pronoun after a long vowel was swallowed 3 times (يْشوفَه زوارك -> yshoof, يْشوفونَه الهلال -> yshoofoon / yshoofoona)
   -> no ـه pronoun right after و/ي (+ one letter); say it without the pronoun (أول ما يدخلون، يشوفون الهلال).
 - 26 Dec: a bare list word before a comma got tanween (لِمول، -> lmoolin) -> in a list (2+ commas) every word before a comma takes ال.
 - 26 Dec: مَقَرّكُم (shadda, then the suffix) was spoken maqarrikum again -> no shadda letter directly before a pronoun suffix;
   use a plural with ال instead (والمَقَرّات)."""
import sys, re
line = sys.argv[1]
BANNED = {'شركتك': 'said sharkatak twice; use مقرّكم / عندكم / جهتك instead',
          'شركتكم': 'same risk as شركتك', 'ورشة': 'never workshop, always مصنع',
          'باقتك': '27 Dec: spoken baaktak (k instead of Najdi g), both whisper models wrote باكتك; say it without the word (احجز قبل ...)'}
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
SHADDA = '\u0651'
words = re.findall(r'[\u0621-\u0652\u0640]+', line)
for w in words:
    p = plain(w)
    if len(p) >= 4 and re.search(r'[وي].?ه$', p):
        bad.append(f'{w}: -ah pronoun after a long vowel was swallowed 3 times on 26 Dec (يشوفه, يشوفونه) - say it without the pronoun')
    units = re.findall(r'([\u0621-\u064A])([\u064B-\u0652\u0640]*)', w)
    for suf in ('كم', 'كن', 'هم', 'ك', 'ه'):
        if p.endswith(suf) and len(p) >= len(suf) + 3:
            letter, marks = units[len(units) - len(suf) - 1]
            if SHADDA in marks and not any(v in marks for v in (FATHA, DAMMA, KASRA, '\u0652')):
                bad.append(f'{w}: shadda right before the suffix «{suf}» - مَقَرّكُم was spoken maqarrikum (23 + 26 Dec); use a plural with ال')
            break
if line.count('،') >= 2:
    for m in re.finditer(r'([\u0621-\u0652\u0640]+)\s*،', line):
        p = plain(m.group(1))
        if not re.match(r'^(و|ب|ف)?(ال|لل)', p):
            bad.append(f'{m.group(1)}: bare list word before a comma - لِمول، was spoken lmoolin (26 Dec); write it with ال (للمولات، والفنادق)')
# 27 Dec run B: «نْحَوِّل» at the very start of a line (consonant + sukun) came out as «انحول» (prothetic a) in 1 of 3 takes:
# large-v3 heard انحول in the mix and say_check put anhawwil 4.6 above nhawwil. Start a line with a vowelled word instead.
_first = re.findall(r'[\u0621-\u0652\u0640]+', line)
if _first:
    _u = re.findall(r'([\u0621-\u064A])([\u064B-\u0652\u0640]*)', _first[0])
    if _u and '\u0652' in _u[0][1] and _u[0][0] not in 'اأإآ':
        bad.append(f'{_first[0]}: the line starts with a consonant + sukun - spoken with a helping vowel (انحول, 27 Dec); start with a vowelled word')
# 29 Dec run B: «تِرَحِّب بِضُيوفَك» - the b of بِ was swallowed after the b ending ترحب (check_speech heard «ترحب ضيوفك», phone_sync
# found the lips open on both b's). The same consonant at the end of one word and the start of the next merges: rewrite.
_ws = [plain(w) for w in re.findall(r'[\u0621-\u0652\u0640]+', line)]
for _a, _b in zip(_ws, _ws[1:]):
    if _a and _b and _a[-1] == _b[0] and _a[-1] not in 'اويىةءه' and not _b.startswith('ال'):
        print(f'WARN {_a} {_b}: the same consonant ends one word and starts the next - the b of ترحب بضيوفك was swallowed (29 Dec), '
              f'بدت تمتلي came out fine the same day. Prefer a rewrite; else say_check the line with the second consonant dropped')
# 1 Jan 2027 run B: «إِحْنا بْرودا لِلأَفْراح» was spoken broodan (tanween on the brand after «إحنا»): both large Whisper models wrote
# «بروداً» and say_check gave broodan only -2.1 below brooda (a letter that is not spoken costs about -10). Never put the brand
# name right after «إحنا» (a nominal sentence invites the formal nunation); leave the brand to the endcard or say «مع برودا» at the very end.
for _a, _b in zip(_ws, _ws[1:]):
    if _a in ('احنا', 'إحنا', 'حنا', 'نحن') and _b.startswith('برود'):
        bad.append(f'{_a} {_b}: the brand right after «إحنا» was spoken with tanween (broodan, 1 Jan 2027) - rewrite without it')
for b in bad: print('FAIL', b)
print('OK - line can be generated' if not bad else f'{len(bad)} problem(s): rewrite before spending credits')
sys.exit(1 if bad else 0)
