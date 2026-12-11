# Øvre grense for boutgifter i bostøtten (boutgiftstak), forskrift om bostøtte § 3.
# Satsene endres vanligvis 1. juni. Oppdater tallene og GJELDER_FRA her, så endres alle faner.
GJELDER_FRA = '1. juni 2026'
LOV = 'https://lovdata.no/dokument/SF/forskrift/2012-11-29-1283/%C2%A73'
SYSTEM = 'https://x09.ksx.no/system.php?item=34543&ok=pjzhfvtb2rn0d8w'  # Compilo: Grenseverdier (bostøttesystemet)
GRUNN = {1: 92234, 2: 113774, 3: 125977, 4: 138182, 5: 150385}  # landet ellers, kr per år
LORENSKOG_TILLEGG = 12720
SPESIAL_TILLEGG = 5724

def kr(n): return f'{n:,}'.replace(',', ' ')
def tak(n): return GRUNN[n] + LORENSKOG_TILLEGG
def mnd(n): return round(tak(n) / 12)
def navn(n): return '1 person' if n == 1 else ('5 eller flere' if n == 5 else f'{n} personer')
def liste(per='begge'):
    if per == 'mnd':
        return '\n'.join(f'- {navn(n)}: {kr(mnd(n))} kr i måneden' for n in GRUNN)
    return '\n'.join(f'- {navn(n)}: {kr(tak(n))} kr per år ({kr(mnd(n))} kr i måneden)' for n in GRUNN)
def kort():
    return '; '.join(f'{navn(n)} {kr(mnd(n))}' for n in GRUNN) + ' kr i måneden'
