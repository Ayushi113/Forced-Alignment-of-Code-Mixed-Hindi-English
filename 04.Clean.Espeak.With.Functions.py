################################################################################################################################### 
## Author: Ayushi P (Trinity College Dublin), Pamir Gogoi and Kevin Tang (UFlorida)
## --------------------------------------------------------------------------------------------------------------------------------
## This is step II of cleanspeakIPA. 
## In the first step, geminates (X: --> X X), vowel length (V: --> V), nasal place (ã --> a N/M/NG) have been handled.
## Output is stored in IntermediateOutput.txt. The file IntermediateOutput.txt will be input here.
## This script will handle:
## 	a) extra schwa deletion, 
## 	b) geminates (X X --> X:) 
## 	c) addition of nasal place (as in messenger --> m e s e N ʤ a r)
##	d) dual pronunciation for ph - F. 
##	e) aspirate voiced -- r. h --> r.ʰ
################################################################################################################################### 
import operator, sys
from itertools import groupby

TaggedFile = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/17.Corrected.Espeak.Devnagri.With.SpellCheck.HinEng.txt').read().splitlines()

TaggedFile = [line.rstrip('\n\r').split('\t') for line in TaggedFile]
#print(TaggedFile[0:10])
NasalConditioners = {'b':'m', 'bʰ':'m', 'd̪':'n', 'd̪ʰ':'n', 't̪':'n', 't̪ʰ':'n', 'ʈ':'n', 'ʈʰ':'n', 'ɖ':'n', 'ɖʰ':'n', 'ɡ':'ŋ', 'ɡʰ':'ŋ', 'ʤ':'n', 'ʤʰ':'n'}
NasalVowels = {'ẽ':'e', 'õ':'o', 'ĩ':'i', 'ɛ̃':'ɛ', 'ũ':'u', 'ã':'a', 'ẽː':'ẽ', 'ɛ̃ː':'ɛ̃', 'ũː':'ũ'}
ListVowels = ['ə','ə̃','a', 'ã','ɪ','i', 'ĩ','ʊ','ʊ̃','u','ũ', 'e', 'ẽ','ɛ','ɛ̃','ɔ','ɔ̃','o','õ']
newPron = []

def AddPositionVowel(ipa, pos):
    pos = int(pos.split(',')[0])
    ipa.insert((pos-1), 'ə')
    return ipa
    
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
    if pos == str(0):
       return ipa
    pos = int(pos[1])
    count, corrected = 0, []
    CountVowels = [phs for phs in ipa if phs in ListVowels]
    CountConsonants = [phs for phs in ipa if phs not in ListVowels]
    for idx, ph in enumerate(ipa):
        if ph in CountConsonants:
           corrected.append(ph)
        elif ph in CountVowels:
             count = count + 1
             if count == pos:
                del[ipa[idx]]
             else:
                corrected.append(ph)
    #print(ipa, type(ipa), "position vowels")
    return ipa

def MapGeminatesBack(ipa):
    gems = []
    for phs in range(len(ipa)):
        if ipa[phs] in ListVowels or phs == len(ipa)-1:
            gems.append(ipa[phs])        
        elif phs == len(ipa)-1:
            gems.append(ipa[phs])
        elif phs < len(ipa)-1 and ipa[phs] not in ListVowels:
            if ipa[phs] != ipa[phs+1]:
               gems.append(ipa[phs])
            elif ipa[phs] == ipa[phs+1] or ipa[phs] == ipa[phs+1]+'ʰ':
                 #print("Geminate detected..")
                 gem = ipa[phs] + 'ː'
                 ipa[phs+1] = ''
                 gems.append(gem)     
    return (' '.join(gems)).split()

def HandlePhF(ipa):
    #print("Here--", ipa)
    copy = ipa
    if 'pʰ' in ipa:
        copyP = copy.replace('pʰ', 'f')
        #print(ipa, copy, "Ph to F")
        return ipa, copyP
    elif 'f' in ipa:
        copyF = copy.replace('f', 'pʰ')
        #print(ipa, copy, "F to Ph")
        return ipa, copyF
    else:
        return ipa


def StepIIClean(ortho, ipa, posn):
    cleaned_ipa = []
    cop = ''
    #print(ortho, ipa, posn, "AS YI")
    ipaR = ipa.replace("r. h", "r.ʰ")
    ipaR = ipa.split(' ')
    #print(ipaR, "after split")
    ipaN = CleanNasals(ipaR)
    ipaV = DeletePositionVowels(ipaN, posn)    
    ipaG = MapGeminatesBack(ipaV)
    print(ipaG, "Cleaned!!!")
    return " ".join(ipaG)
#newPronu = StepIIClean('xys', 'k ĩ g', 'v2')

HE_Tags = []
with open('../text_data/18.SecondPass.Full.Devnagri.Lexicon.txt', 'w') as myfile:
     for oi_pair in TaggedFile:
         correct_pron = StepIIClean(oi_pair[0], oi_pair[1], oi_pair[3])
         if 'pʰ' in correct_pron or 'f' in correct_pron:
            correct_pHron, copyOF = HandlePhF(correct_pron)
            toPHile = [oi_pair[0], oi_pair[1], correct_pHron]
            toFile = [oi_pair[0], oi_pair[1], copyOF]
            HE_Tags.append([toPHile[0], correct_pHron, oi_pair[7]])
            HE_Tags.append([toFile[0], copyOF, oi_pair[7]])
            print('Writing to file..')
            print(toPHile,'\n')            
            print(toFile,'\n')
            myfile.write('\t'.join(toPHile) + '\n')
            myfile.write('\t'.join(toFile) + '\n')
         else:
            toFile = [oi_pair[0], oi_pair[1], correct_pron]
            HE_Tags.append([toFile[0], correct_pron, oi_pair[7]])
            print('Writing to file..')
            print(toFile,'\n')
            myfile.write('\t'.join(toFile) + '\n')

with open('../text_data/19.Secondpass.English.In.Devnagri.txt', 'w') as Efile, open('../text_data/20.Secondpass.Hindi.In.Devnagri.txt', 'w') as Hfile:
     for HE_pair in HE_Tags:
         if HE_pair[2] == 'E':
            Efile.write('\t'.join(HE_pair) + '\n')
         elif HE_pair[2] == '0':
            Hfile.write('\t'.join(HE_pair) + '\n')

         
         


    
