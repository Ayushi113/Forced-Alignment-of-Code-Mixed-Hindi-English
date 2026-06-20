################################################################################################################################### 
## Author: Ayushi P (Trinity College Dublin)
## Design authors: Pamir Gogoi and Kevin Tang (UFlorida)
## --------------------------------------------------------------------------------------------------------------------------------
## This is step II of cleanspeakIPA. 
## In the first step, geminates (X: --> X X), vowel length (V: --> V), nasal place (ã --> a N/M/NG) have been handled.
## Output is stored in IntermediateOutput.txt. The file IntermediateOutput.txt will be input here.
## This script will handle:
## 	a) extra schwa deletion, 
## 	b) geminates (X X --> X:) 
## 	c) addition of nasal place (as in messenger --> m e s e N j a r)
##	d) dual pronunciation for ph - F. 
################################################################################################################################### 
import operator, sys
from itertools import groupby


ipa_out_path = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/19.Parallel.Devnagri.Espeak.Cleaned.FirstPass.txt').read().splitlines()
lines = set(ipa_out_path)

ipadict_cleaned = [tuple(i.rstrip('\n\r').split('\t')) for i in lines]
NasalConditioners = {'b':'m', 'bʰ':'m', 'd̪':'n', 'd̪ʱ':'n', 'd':'n', 'ʈ':'n', 'ɖ':'n', 'ɖʱ':'n', 'ɡ':'ŋ', 'ɡʱ':'ŋ', 'ʤ':'n'}
NasalVowels = {'ẽ':'e', 'õ':'o', 'ĩ':'i', 'ɛ̃':'ɛ', 'ũ':'u', 'ã':'a', 'ẽː':'ẽ', 'ɛ̃ː':'ɛ̃', 'ũː':'ũ'}
ListVowels = ['ə','ə̃','a', 'ã','ɪ','i', 'ĩ','ʊ','ʊ̃','u','ũ', 'e', 'ẽ','ɛ','ɛ̃','ɔ','ɔ̃','o','õ']
newPron = []
def CleanNasals(ipa): 
    cl_ipa = []
    for phs in range(len(ipa)):
        if phs < (len(ipa)-1):
           rtcontext = ipa[phs+1]
        elif phs == (len(ipa)-1):
             rtcontext = ''

        if rtcontext in NasalConditioners.keys() and ipa[phs] in NasalVowels.keys():
             sequence = (NasalVowels[ipa[phs]] + ' ' + NasalConditioners[rtcontext]).split(' ')
             vowel, added_nasal = sequence[0], sequence[1]
             cl_ipa.append(vowel)
             cl_ipa.append(added_nasal)
        else:
            cl_ipa.append(ipa[phs])
    return cl_ipa

def DeletePositionVowels(ipa, pos):
    pos = int(pos[1])
    count, corrected = 0, []
    CountVowels = [phs for phs in ipa if phs in ListVowels]
    CountConsonants = [phs for phs in ipa if phs not in ListVowels]
    for ph in ipa:
        if ph in CountConsonants:
           corrected.append(ph)
        elif ph in CountVowels:
             count = count + 1
             if count == pos:
                del[ipa[count+1]]
                print(ipa, "vo")
             else:
                corrected.append(ph)
    print(ipa, "position vowels")
    return ipa

def MapGeminatesBack(ipa):
    gems = []
    print(ipa)
    for phs in range(len(ipa)):
        if phs == len(ipa)-1:
            gems.append(ipa[phs])
        elif phs < len(ipa)-1:
            if ipa[phs] != ipa[phs+1]:
               print(ipa[phs])
               gems.append(ipa[phs])
            elif ipa[phs] == ipa[phs+1] :
                 print("Geminate detected..")
                 gem = ipa[phs] + 'ː'
                 del[ipa[phs+1]]
                 gems.append(gem)
        
    print(gems, "geminates")    
    return gems
def HandlePhF(ipa):
    for idx, phs in enumerate(ipa):
        if phs == 'pʰ':
           ipa[idx] = 'f'
        else:
            continue
    print(ipa, "PhF")
    return ipa


def StepIIClean(ortho, ipa):
    cleaned_ipa = []
    ipa = ipa.split(' ')
    ipa = CleanNasals(ipa)
    ipa = HandlePhF(ipa)
    #ipa = DeletePositionVowels(ipa, posn)
    ipa = MapGeminatesBack(ipa)
    return ipa



#newPronu = StepIIClean('xys', 'k ĩ g', 'v2')
with open('../text_data/20.Parallel.Devnagri.Espeak.Cleaned.SecondPass.txt', 'w') as myfile:
     for oi_pair in ipadict_cleaned:
         correct_pron = StepIIClean(oi_pair[0], oi_pair[1])
         toFile = [oi_pair[0], oi_pair[1], ' '.join(correct_pron)]
         print('Writing to file..')
         print(toFile,'\n')
         myfile.write('\t'.join(toFile) + '\n')

## g doesn't seem to be doing it ##
## words like "bank" push the nasalization onto the vowels ##

## Also a minimal pair -- "saat/Saant" not sure if pronounced out loud!




    
