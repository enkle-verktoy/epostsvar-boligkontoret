# Lenker fra «BOL x.y.z» i tekst til rutinen i Compilo.
import re
OK = '&ok=pjzhfvtb2rn0d8w'
BOL = {'1.1.1': 34405, '1.1.2': 34406, '1.1.3': 34351, '1.2.1': 34349, '1.2.2': 34350, '1.2.3': 34537,
       '2.1.1': 34352, '2.1.2': 34353, '2.1.4': 34355, '2.1.5': 34356, '2.2.1': 34357, '2.2.2': 34358,
       '2.2.3': 34359, '2.3.1': 34360, '2.3.2': 34485, '2.3.3': 34361, '2.3.4': 34362, '2.3.5': 34363,
       '2.3.6': 34364, '2.3.7': 34365, '2.3.8': 34411, '2.3.9': 34412, '2.4.1': 34366, '2.4.2': 34367,
       '2.5.1': 34345, '2.5.2': 34368, '2.5.3': 34369, '2.5.4': 34346, '2.5.5': 34370, '3.1.1': 34371,
       '3.1.2': 34372, '3.1.3': 34373, '3.1.4': 34506, '3.2.1': 34374, '3.2.2': 34413, '3.2.3': 34375,
       '3.3.1': 34431, '3.3.2': 34432, '3.3.3': 34433, '3.3.4': 34434, '3.3.5': 34435, '3.3.6': 34436}

def url(nr):
    return 'https://x09.ksx.no/system.php?item=%d%s' % (BOL[nr], OK)

_RX = re.compile(r'(?<!\[)BOL (\d\.\d\.\d)((?:(?:, | og )\d\.\d\.\d)*)(?![^\[]*\]\()')

def lenk(t):
    if not t or 'BOL ' not in t:
        return t
    def sub(m):
        første = m.group(1)
        ut = '[BOL %s](%s)' % (første, url(første)) if første in BOL else m.group(0)[:4 + len(første)]
        for sep, nr in re.findall(r'(, | og )(\d\.\d\.\d)', m.group(2)):
            ut += sep + ('[%s](%s)' % (nr, url(nr)) if nr in BOL else nr)
        return ut
    return _RX.sub(sub, t)

def doc(i):
    return 'https://x09.ksx.no/system.php?item=%d%s' % (i, OK)
