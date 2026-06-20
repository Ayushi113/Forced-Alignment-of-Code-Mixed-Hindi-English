import re, nltk, itertools
from itertools import cycle, islice
import numpy as np


original_lex = open('../text_data/23.PBCM.Full.Rom.Dev.Lexicon_PG.txt').read().splitlines()
#original_lex = [lex.split('\t') for lex in original_lex]
original_lex = [line for line in original_lex if 'pʰ' not in line]
print(original_lex)
pronunciation_lex = [lex.split('\t')[1] for lex in original_lex if lex.split('\t')[1] != '']
espeak_lex = [[word.replace(' ', ''),word.strip()] for word in pronunciation_lex]

with_PhFJz = []
Pronmap_Jz = {'J':'J,z', 'Jː':'Jː,zː', 'z':'z,J', 'zː':'zː,Jː', 'f':'pʰ,f'}
Pronmap_vars = Pronmap_Jz.keys()


def produce_alternates(pron):
    var_phs = [(ph, Pronmap_Jz[ph].split(',')) for ph in pron if ph in Pronmap_Jz.keys() and ',' in Pronmap_Jz[ph]]    
    varkeys = [val[0] for val in var_phs]
    vals = [val[1] for val in var_phs]
    val_prods = list(itertools.product(*vals))
    return val_prods, varkeys


def GenerateVariantPron(pron):
    alt_prons, variants = produce_alternates(pron)
    for idx, ph in enumerate(pron):
        if ph not in variants:
           pron[idx] = ph
    variants_in_string = [(x) for x,y in enumerate(pron) if y in variants]
    varPronList = []        
    for ap in alt_prons[:]:
        for var, alt in zip(variants_in_string, ap):
            pron[var] = alt
        
        k = ' '.join(pron)
        varPronList.append(k.split(' '))        
    return varPronList


for orth_pron in espeak_lex:
    print(orth_pron)

    old = '\t'.join(orth_pron)
    print(old)
    pron = orth_pron[1].split()
    in_vars = lambda pron, Pronmap_vars: any(i in Pronmap_vars for i in pron)

    if in_vars:
       variants = GenerateVariantPron(pron)
       grid = [''.join(orth_pron[0])+'\t'+' '.join(var) for var in variants]
       for x in grid:
          with_PhFJz.append(x)
    else:
        with_PhFJz.append(old)
#grid_PhFJz = [item for sublist in with_PhFJz for item in sublist]
print(with_PhFJz)
grid_phfJz = []

for orth_pron in with_PhFJz:
    orth_pron = orth_pron.split('\t')
    #Fix f/p = P:
    orth_pron[0] = orth_pron[0].replace('f', 'P').replace('pʰ', 'P')
    #Fix R:
    orth_pron[0] = orth_pron[0].replace('r', 'ɾ').replace('ɹ', 'ɾ')
    orth_pron[1] = orth_pron[1].replace('r', 'ɾ').replace('ɹ', 'ɾ')
    #Fix diacritics:
    orth_pron[0] = orth_pron[0].replace('.','4').replace('̃', '3').replace('ː', '2').replace('̪', '1')
    orth_pron[1] = orth_pron[1].replace('.','4').replace('̃', '3').replace('ː', '2').replace('̪', '1')
    #Fix j = y
    orth_pron[0] = orth_pron[0].replace('j','y')
    orth_pron[1] = orth_pron[1].replace('j','y')

    orth_pron = '\t'.join(orth_pron)
    grid_phfJz.append(orth_pron)

# For J/z
grid_phfcs = []
grid_phfcz = []
grid_phfJs = []


# For P
grid_pfJz = []
grid_phsJz = []
grid_psJz = []
#1. ph.f.c.s =  J,z --> c,s
for orth_pron in grid_phfJz:
    orth_pron = orth_pron.split('\t')

    orth_psJz = [orth_pron[0], orth_pron[1].replace('pʰ', 'p').replace('f', 's')]
    grid_psJz.append(orth_psJz)

    orth_phsJz = [orth_pron[0], orth_pron[1].replace('f','s')]
    grid_phsJz.append(orth_phsJz)

    orth_pfJz = [orth_pron[0], orth_pron[1].replace('pʰ', 'p')]
    grid_pfJz.append(orth_pfJz)


    orth_phfcs = [orth_pron[0], orth_pron[1].replace('J', 'c').replace('z', 's')]
    grid_phfcs.append(orth_phfcs)

    orth_phfcz = [orth_pron[0], orth_pron[1].replace('J','c')]
    grid_phfcz.append(orth_phfcz)

    orth_phfJs = [orth_pron[0], orth_pron[1].replace('z','s')]
    grid_phfJs.append(orth_phfJs)


with open('../grid_lexicons/ph.f.J.z.txt', 'w') as outF1:
     for op in grid_phfJz:
         outF1.write(op)
         outF1.write('\n')

with open('../grid_lexicons/ph.f.c.s.txt', 'w') as outF2:
     for op in grid_phfcs:
         outF2.write('\t'.join(op))
         outF2.write('\n')

with open('../grid_lexicons/ph.f.c.z.txt', 'w') as outF3:
     for op in grid_phfcz:
         outF3.write('\t'.join(op))
         outF3.write('\n')

with open('../grid_lexicons/ph.f.J.s.txt', 'w') as outF4:
     for op in grid_phfJs:
         outF4.write('\t'.join(op))
         outF4.write('\n')

with open('../grid_lexicons/p.s.J.z.txt', 'w') as outF5:
     for op in grid_psJz:
         outF5.write('\t'.join(op))
         outF5.write('\n')

with open('../grid_lexicons/p.f.J.z.txt', 'w') as outF6:
     for op in grid_pfJz:
         outF6.write('\t'.join(op))
         outF6.write('\n')

with open('../grid_lexicons/ph.s.J.z.txt', 'w') as outF7:
     for op in grid_phsJz:
         outF7.write('\t'.join(op))
         outF7.write('\n')


'''
1. ph.f.c.s =  J,z --> c,s
2. ph.f.c.z = J --> c
3. ph.f.J.s = z --> s

Maj-BL
'''


