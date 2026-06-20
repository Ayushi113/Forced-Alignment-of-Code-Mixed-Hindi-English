#source bigrams: https://stackoverflow.com/questions/21844546/forming-bigrams-of-words-in-list-of-sentences-with-python
#source cross-variants: https://stackoverflow.com/questions/59234200/update-list-using-dictionary-when-values-are-lists-of-different-lengths/59234726?noredirect=1#comment104681997_59234726
import re, nltk, itertools
from itertools import cycle, islice
import numpy as np

engwords_in_devn = open('../text_data/19.Secondpass.English.In.Devnagri.txt').read().splitlines()
pronmap_hin_dev = open('../text_data/27.Pron.Map.H2E.Rhotic.txt').read().splitlines()
tripthongs_map = {'a ʊ r': 'aʊə', 'a i e': 'aɪə'}
context_sensitive_map = {'a i': 'aɪ', 'a ɪ':'aɪ', 'a j': 'aɪ', 'a ʊ': 'aʊ', 'ə ɾ':'əɾ'}

def tripthongs(pr):
    con_trips = []
    dup_pr = pr
    for i,let in enumerate(pr):
        print(len(pr), i)
        if i != len(pr)-2 and i != len(pr)-1:
           trigram = pr[i] + ' ' + pr[i+1] + ' ' + pr[i+2]
           print(trigram)
           if trigram in tripthongs_map.keys():
              print(pr)
              con_trips.append(tripthongs_map[trigram])
              print(con_trips, 'j')
              print(pr[i], pr[i+1], pr[i+2])
              pr.pop(i+1)
              pr.pop(i+1)  ## because length has shortened, i has moved behind
              print(pr)
           else:
              con_trips.append(pr[i])
        elif i == len(pr)-1 and pr[i-2] + ' ' + pr[i-1] + ' ' + pr[i] not in tripthongs_map.keys():
             con_trips.append(pr[i])
        elif i == len(pr)-2 and pr[i-1] + ' ' + pr[i] + ' ' + pr[i+1] not in tripthongs_map.keys():
             con_trips.append(pr[i])
    return con_trips

def context_sensitive(pr):
    con_pron = []
    for i,let in enumerate(pr):
        print(len(pr), i)
        if i != len(pr)-1:
           bigram = pr[i] + ' ' + pr[i+1]
           if bigram in context_sensitive_map.keys():
              con_pron.append(context_sensitive_map[bigram])
              pr.pop(i+1)
           else:
              con_pron.append(pr[i])
        elif i == len(pr)-1 and pr[i-1] + ' ' + pr[i] not in context_sensitive_map.keys():
             con_pron.append(pr[i])        
    return con_pron




  
def convert_to_dic(lis):
    dic = {word.split('\t')[0] : word.split('\t')[1] for word in lis}
    return dic

EngDevn, PronmapH2E = convert_to_dic(engwords_in_devn), convert_to_dic(pronmap_hin_dev)

def product(ar):   
    result = 1
    for i in range(0, len(ar)): 
        result = result * ar[i] 
    return result

def produce_alternates(pron):
    var_phs = [(ph, PronmapH2E[ph].split(',')) for ph in pron if ph in PronmapH2E.keys() and ',' in PronmapH2E[ph]]    
    varkeys = [val[0] for val in var_phs]
    vals = [val[1] for val in var_phs]
    print(vals)
    val_prods = list(itertools.product(*vals))
    return val_prods, varkeys
    
    
def GenerateVariantPron(pron):
    alt_prons, variants = produce_alternates(pron)
    for idx, ph in enumerate(pron):
        if ph not in variants:
           pron[idx] = PronmapH2E[ph]
    variants_in_string = [(x) for x,y in enumerate(pron) if y in variants]
    varPronList = []        
    for ap in alt_prons[:]:
        for var, alt in zip(variants_in_string, ap):
            pron[var] = alt
        
        k = ' '.join(pron)
        varPronList.append(k.split(' '))
        
    return varPronList

def AddVariants2Lexicon(dic):
    newVocab = {}
    for orth, pron in EngDevn.items():
        
        pron = pron.split(' ')
        print(orth, pron, '\n')
        pron = tripthongs(pron)
        pron = context_sensitive(pron)
        print(pron)
        varProns = GenerateVariantPron(pron)
        newVocab[orth] = varProns
    return newVocab
withAllVariants = AddVariants2Lexicon(EngDevn)

def Dict2MultipleKeyList(dic):
    mult_keys = []
    for key, val in dic.items():
        val= [idx[:-1] if idx[-1] == 'ɡ' and idx[-2] == 'ŋ' else idx for idx in val]        
        if len(val) > 1:
            val_list = ','.join([' '.join(idx) for idx in val])            
            kv_pair = [key, val_list]
            mult_keys.append(kv_pair)
        else:
            kv_pair = [key, ' '.join(val[0])]
            mult_keys.append(kv_pair)
    return mult_keys


newLexicon = Dict2MultipleKeyList(withAllVariants)
with open('../text_data/28.Rhotic.EnglishWords.With.Pron.Variants.txt', 'w') as outfile:
    for wp_pair in newLexicon:
        print(wp_pair)
        outfile.write('\t'.join(wp_pair))
        outfile.write('\n')
print("New lexicon with Pronunciation Variants created ...")


