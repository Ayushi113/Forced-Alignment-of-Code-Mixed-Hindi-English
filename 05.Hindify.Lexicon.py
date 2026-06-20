import re
## 
CombinedLex = open('../text_data/11.Roman.PBCM.British.US.Parallel.txt').read().splitlines()
BritLex = {word.split('\t')[0]:word.split('\t')[1].strip().split(' ') for word in CombinedLex[1:]}
USLex = {word.split('\t')[0]:word.split('\t')[2].strip().split(' ') for word in CombinedLex[1:]}
rulesE2H = open('../text_data/21.Pron.Map.Rhotic.Brit2Hin.txt').read().splitlines()
rulesE2H = {word.split('\t')[0]:word.split('\t')[1] for word in rulesE2H}

potentialRhotic = {'aɪə':['aɪɚ'], 'ɔː':['ɔːɹ','oːɹ'], 'ɑː':['ɑːɹ'],'ə':['ɚ'],'eə':['ɛɹ'], 'ʊə':['ʊɹ'], 'uː':['ʊɹ'], 'ɜː':['ʊɹ'], 'aʊə':['aɪʊɹ'],'iə':['ɪɹ']}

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
                 pronUK[idx] = usQV
    print(pronUK, '--after rhotic')
    for idx, ph in enumerate(pronUK):
        if ph in rulesE2H.keys():
           pronUK[idx] = rulesE2H[ph]
    pronUK = [let for let in pronUK if let != '']
    pronUK = ' '.join(pronUK)
    pronUK = pronUK.replace('ɾ ɾ', 'ɾ')
    print(pronUK.split(' '), '--after hindification')
    return pronUK#exit(0)          


RhoticBritLex = {}
for key, val in BritLex.items():
    print(key)
    RhoticBrit = add_rhoticity(val, USLex[key])
    RhoticBritLex[key] = RhoticBrit

with open('../text_data/22.Hindified.Roman.PBCM.txt', 'w') as f:
    [f.write('{0}\t{1}\n'.format(key, value)) for key, value in RhoticBritLex.items()]

