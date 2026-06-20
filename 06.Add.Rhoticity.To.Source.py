import re
## Tolerating aneurysm, and connoisseuir
CombinedLex = open('../text_data/25.Source.British.US.Lexicon.txt').read().splitlines()
BritLex = {word.split('\t')[0]:word.split('\t')[1].strip().split(' ') for word in CombinedLex[1:]}
USLex = {word.split('\t')[0]:word.split('\t')[2].strip().split(' ') for word in CombinedLex[1:]}
cleanUP = {'iː':'I','uː':'U','ɑː':'A','ɔː':'Q','ɜː':'ɜ','oː':'O','tʃ':'c','dʒ':'J'}

potentialRhotic = {'aɪə':['aɪɚ'], 'ɔː':['ɔːɹ','oːɹ'], 'ɑː':['ɑːɹ'],'ə':['ɚ'],'eə':['ɛɹ'], 'ʊə':['ʊɹ'], 'uː':['ʊɹ'], 'ɜː':['ʊɹ'], 'aʊə':['aɪʊɹ'],'iə':['ɪɹ']}
modifiedRhotic = {'aɪɚ':'aɪə ɹ', 'ɔːɹ':'Q ɹ', 'oːɹ':'O ɹ', 'ɑːɹ':'A ɹ', 'ɚ':'ə ɹ', 'ɛɹ':'ɛ ɹ', 'ʊɹ':'ʊə ɹ', 'aɪʊɹ':'aʊə ɹ', 'ɪɹ':'iə ɹ'}
def check_vicinity(pronUK, pronUS, ukP, idx):
    prox,vic,usQV = [], False, ''
    if idx == 0:
       prox = range(0,2)
    else:
        prox = range(idx-1, idx+2)
    for usP in potentialRhotic[ukP]:
        for idUS, phUS in enumerate(pronUS):
            if phUS == usP and idUS in prox:
                vic = True
                usQV = usP
    return vic, usQV
    

def add_rhoticity(pronUK, pronUS):
    pronUK = [re.sub(r"[ˈ|ˌ]", "", pr) for pr in pronUK]
    pronUS = [re.sub(r"[ˈ|ˌ]", "", pr) for pr in pronUS]
    print(pronUK, '--before')
    for idx, ph in enumerate(pronUK):
        if ph in potentialRhotic.keys():
           eqvExists = any(phUS in pronUS for phUS in potentialRhotic[ph])
           if eqvExists:
              vicinity, usQV = check_vicinity(pronUK, pronUS, ph, idx)
              if vicinity == True:
                 pronUK[idx] = modifiedRhotic[usQV]
    for idx, ph in enumerate(pronUK):
        if ph in cleanUP.keys():
           pronUK[idx] = cleanUP[ph]
    pronUK = ' '.join(pronUK)
    pronUK = pronUK.replace('ɹ ɹ', 'ɹ')
    print(pronUK.split(' '), '--after')
    return pronUK#exit(0)          


RhoticBritLex = {}
for key, val in BritLex.items():
    print(key)
    RhoticBrit = add_rhoticity(val, USLex[key])
    RhoticBritLex[key] = RhoticBrit

with open('../text_data/25.Source.Lexicon.Rhoticized2.txt', 'w') as f:
    [f.write('{0}\t{1}\n'.format(key, value)) for key, value in RhoticBritLex.items()]

