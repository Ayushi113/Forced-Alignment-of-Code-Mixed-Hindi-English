import re
CombinedLex = open('../text_data/24.Source.British.US.Lexicon.txt').read().splitlines()
BritLex = {word.split('\t')[0]:word.split('\t')[1].strip().split(' ') for word in CombinedLex[1:]}
USLex = {word.split('\t')[0]:word.split('\t')[2].strip().split(' ') for word in CombinedLex[1:]}
RhoticMap = {'aɪɚ':'aɪə','oːɹ':'ɔː', 'ɔːɹ':'ɔː','ɑːɹ':'ɑː','ɚ':'ə','ɛɹ':'eə','ɪɹ':'iə','ʊɹ':'ʊə','aɪʊɹ':'aʊə'}
RhoticReverse = {v:k for k, v in RhoticMap.items()}

def mapRhotics():
    for key1, val1 in USLex.items():
        BritLex[key1] = [re.sub(r"[ˈ|ˌ]", "", pr) for pr in BritLex[key1]]
        USLex[key1] = [re.sub(r"[ˈ|ˌ]", "", pr) for pr in USLex[key1]]
        rhoUS = [RhoticMap[rh] for rh in USLex[key1] if rh in RhoticMap.keys()]       
        for idx, pr in enumerate(BritLex[key1]):
            if pr in rhoUS:
               BritLex[key1][idx] = RhoticReverse[pr]
               rhoUS.remove(pr)            
    return BritLex

newBritLex = mapRhotics()
with open('../text_data/09.Roman.Americanized.British.txt', 'w') as f:
    [f.write('{0}\t{1}\n'.format(key, ' '.join(value))) for key, value in BritLex.items()]
