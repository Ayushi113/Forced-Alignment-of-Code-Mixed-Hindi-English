#source levenshtein: https://stackoverflow.com/questions/2460177/edit-distance-in-python
#source depth: https://stackoverflow.com/questions/18098326/dynamically-declare-create-lists-in-python
# source append to Dic: https://stackoverflow.com/questions/3199171/append-multiple-values-for-one-key-in-a-dictionary
import re, nltk
eng_lexicon = open('../text_data/25.Borrowed.BS.Lexicon.txt')
words_with_variants = open('../text_data/22.EnglishWords.With.Pron.Variants.txt').read().splitlines()
cons_vowel_tags = open('../text_data/26.Phoneme.List.Librispeech.CV.Tags.txt').read().splitlines()
cons_vowel_tags = [word.split('\t') for word in cons_vowel_tags if '\t' in word]
CV_dic = dict()

for line in cons_vowel_tags:
    if line[1] in CV_dic:
        CV_dic[line[1]].append(line[0])
    else:
        CV_dic[line[1]] = [line[0]]
def IsEquivalent(str1, str2):
    str2 = CheckDipthongs(str2)
    beg_s1, beg_s2 = str1[0], str2[0]
    print(str1, str2, beg_s1, beg_s2)
    if beg_s1 in CV_dic['Vowel'] and beg_s2 in CV_dic['Vowel']:
        print("IS W", "---\n\n\n\n")
        return True
    elif beg_s1 in CV_dic['Consonant'] and beg_s2 in CV_dic['Consonant']: 
        return True
    else:
        return False

def IsClose(n1, n2):
    diff = abs(n1 - n2)
    if diff > 2:
        return False
    elif diff <=2:
        return True

def convert_to_dic(lis):
    dic = {word.split('\t')[0] : (word.split('\t')[1]).strip().split() for word in lis}
    return dic

LibriLex = convert_to_dic(eng_lexicon)

dipthongs = {'aʊ': 'a ʊ', 'əl': 'ə l', 'əʊ':'ə ʊ', 'iə':'i ə', 'ʊə': 'ʊ ə'}
def CheckDipthongs(pron):
    pron = [re.sub(r"[ˈ|ˌ|ː]", "", pr) for pr in pron]
    for idx, ph in enumerate(pron):
        if ph in dipthongs.keys():
           pron[idx] = dipthongs[ph]
    return ' '.join(pron).split(' ')

def GetClosestEngWord(dev_phons):
    MinLevDist = []
    SubsetLibriLex = {orth: LibriLex[orth] for orth in LibriLex.keys() if IsClose(len(dev_phons.split(' ')), len(LibriLex[orth]))}# and IsEquivalent(dev_phons.split(' '), LibriLex[orth])}
    if len(SubsetLibriLex.keys()) == 0:
       SubsetLibriLex = LibriLex
    for orth, pron in SubsetLibriLex.items():
        pron = CheckDipthongs(pron)        
        lev_dist = nltk.edit_distance(" ".join(pron).strip(), dev_phons)
        word_lev_pair = [orth, lev_dist]
        MinLevDist.append(word_lev_pair)
        
    min_levdist = min([idx[1] for idx in MinLevDist])
    
    PotentialMatches = [word[0] + ':' + str(word[1]) for word in MinLevDist if word[1] == min_levdist]
    return PotentialMatches

def GenerateEngList(lis):
    ClosestWords = []
    for op_pair in lis:
        op_pair = op_pair.split('\t')
        if ',' in op_pair[1]:
            print(op_pair[0], 'has pronunciation variants..')
            pron_vars = op_pair[1].split(',')
            for vpr in pron_vars:
                ClEngWds = GetClosestEngWord(vpr)
                pron_vs = [op_pair[0], vpr, ','.join(ClEngWds)]
                print(pron_vs)
                ClosestWords.append(pron_vs)
                #exit(0)
        else:
            print(op_pair[0], 'has no pronunciation variants..')
            pron_vs = [op_pair[0], op_pair[1]]
            ClosestWords.append(pron_vs)
    return ClosestWords
PotentialWords = GenerateEngList(words_with_variants)

with open('../text_data/27.Closest.English.Words.txt', 'w') as outfile:
    for pwd in PotentialWords:
        outfile.write(' '.join(pwd))
        outfile.write('\n')
