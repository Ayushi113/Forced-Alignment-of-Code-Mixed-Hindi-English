# Main assumption: Phonetisaurus and Variants must be in the same order#
# source: https://stackoverflow.com/questions/47640407/how-to-split-or-break-a-python-list-into-unequal-chunks-with-specified-chunk-si
import re, kenlm
from itertools import accumulate

PronFile = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/29.Pron.Variants.With.LM.Scores.txt').read().splitlines()

VariantsFile = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/28.Rhotic.EnglishWords.With.Pron.Variants.txt').read().splitlines()
VariantsSizes = [len(word.split('\t')[1].split(',')) for word in VariantsFile]

Phonetisaurus = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/33.Phonet.Output.txt').read().splitlines()
Phonetisaurus = [word.split('\t') for word in Phonetisaurus]
orthModel = kenlm.Model('/home/ayushi/Tools/kenlm/corpus/Source.Ortho.arpa')

#Phonetisaurus = [[re.sub('', ' ', s[0]).strip(), s[1]] for s in Phonetisaurus]
PhonetChunked = []
s = 0
for varLen in VariantsSizes:
    PhonetChunked.append([Phonetisaurus[s:s+varLen]])
    s = s+varLen


#PhonetChunked = [[next(it) for _ in range(size)] for size in VariantsSizes]

ind = [0] + list(accumulate(VariantsSizes))

PhonetChunked = [Phonetisaurus[ind[i]:ind[i+1]] for i in range(len(ind)-1)]



#Phonetisaurus = [word.split('\t') for word in Phonetisaurus]
#Phonetisaurus = [[re.sub('', ' ', s[0]).strip(), s[1]] for s in Phonetisaurus]

PhonetHinDic = {}
for var, word in zip(PhonetChunked, VariantsFile):
    #var = [v.split('\t') for v in var]
    print(var, word, '\n\n')
    PhonetHinDic[word.split('\t')[0]] = var


NewPronFile = []
for line in PronFile:
    line = line.split('\t')
    varS = line[1].split(',')
    val = []
    for var in varS:
        var = var.split('|')
        var[0] = re.sub(' ', '', var[0])
        val.append(var)
    line = [line[0]] + [val]
    NewPronFile.append(line)

def convert_to_dic(lis):
    dic = {word[0] : word[1] for word in lis}
    return dic
NewPronDic = convert_to_dic(NewPronFile)

for orth, prv in NewPronDic.items():
    prv = [[str(pr[0]), float(pr[1]), float(pr[2])] for pr in prv]
    sor_prv = sorted(prv,key=lambda x: x[2])
    sor_prv2 = []
    sor_prv = [','.join(map(str, sor)) for sor in sor_prv]
    NewPronDic[orth] = sor_prv

CombinedPhonetVars = {}

for dictionary in [NewPronDic, PhonetHinDic]:
    for k,v in dictionary.items():
        if k in CombinedPhonetVars.keys():
            CombinedPhonetVars[k] = [CombinedPhonetVars[k]]
            v = [','.join(d) for d in v]
            CombinedPhonetVars[k].append(v)
        else:
            CombinedPhonetVars[k] = v
#print(CombinedPhonetVars)
    
FinalDic = {}
for key, val in CombinedPhonetVars.items():
        val2 = []
        for elem in val[0]:
                correct = elem.split(',')[0]
                perp = elem.split(',')[2]
                for elem2 in val[1]:
                        spell = elem2.split(',')[0]
                        spellE = elem2.split(',')[1]
                        
                        
                        
                        spellEperp = orthModel.perplexity(spellE)
                        
                        if correct == spell:
                                v2 = "\t".join([correct, perp, spellE, str(spellEperp)])
                                val2.append(v2)
        
        O = '\n'.join(val2)
        
        FinalDic[key] = O
        print(FinalDic[key])
with open('../text_data/34.Sorted.PhonetOutput.txt', 'w') as f:
    [f.write('{0}\n{1}\n\n'.format(key, value)) for key, value in FinalDic.items()]









#for orth, pr
