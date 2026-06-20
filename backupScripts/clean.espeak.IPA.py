import operator, sys

## why is it titled out-path? ##
ipa_out_path = '/home/ayushi/Projects_2019/codemixed_analysis/text_data/DevnEspeakSorted.txt'

cleaning_rules = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/CleaningRules.txt').readlines()
cleaning_rules = [lin.rstrip('\n').split('\t') for lin in cleaning_rules]

cleaning_rules = {d[0]:d[1] for d in cleaning_rules}
print(cleaning_rules.keys())
## reading the file in with codecs -- usual for
lines = open(ipa_out_path).readlines()

lines = set(lines)

ipadict_cleaned = [tuple(i.rstrip('\n\r').split(',')) for i in lines]
#ipadict_cleaned = [(ortho,' ' + ipa + ' ') for ortho,ipa in ipadict_cleaned]
newPron = []

def CleanGeminatesVowels(ortho, ipa):
    cleaned_ipa = []
    ## can delete this later 
    ipa = ipa.replace("ˈ", "")
    ipa = ipa.replace("ˌ", "")
    ipa = ipa.split(' ')
    ### 
    nuMatches = set(ipa) & set(cleaning_rules.keys())

    if len(nuMatches) == 0:
    	cleaned_ipa = ipa

    elif len(nuMatches) >= 1:
         for phon_sequence in ipa:
             if phon_sequence not in cleaning_rules.keys():
                cleaned_ipa.append(phon_sequence)
             elif phon_sequence in cleaning_rules.keys():
                  for psq in cleaning_rules.keys():
                      if phon_sequence == psq:
                         corrected_ph = cleaning_rules[psq]
                         cleaned_ipa.append(corrected_ph)
    return cleaned_ipa

## g doesn't seem to be doing it ##
## words like "bank" push the nasalization onto the vowels ##

## Also a minimal pair -- "saat/saant" not sure if pronounced out loud!
NasalConditioners = {'b':'m', 'bʰ':'m', 'd̪':'n', 'd̪ʱ':'n', 'ʈ':'n', 'ɖ':'n', 'ɖʱ':'n', 'ɡ':'ŋ', 'ɡʱ':'ŋ'}
NasalVowels = {'ẽ':'e', 'ĩ':'i', 'ɛ̃':'ɛ', 'ũ':'u', 'ã':'a'}
print(NasalVowels, NasalVowels.keys())
def CleanNasals(nasal, nipa):
    nipa = nipa.replace("ˈ", "")
    nipa = nipa.replace("ˌ", "")
    nipa = nipa.split(' ')
    print(nasal, nipa, "OLD")
    for ph in range(len(nipa)-1):
    	if nipa[ph] in NasalVowels.keys():
           print(nipa[ph])
           if nipa[ph+1] in NasalConditioners:
              print(nipa[ph])
              added_nasal = NasalVowels[nipa[ph]] + ' '+ NasalConditioners[nipa[ph+1]]
              nipa[ph] = added_nasal
    print(nasal, nipa, "NEW")



    
newPronu = CleanNasals('प्रेजिडेंट','p ɾ e ɟ ɪ ɖ ẽ ʈ')
#newPronu = CleanGeminatesVowels('अकिला','ʤʱː k uː l ˌaː')




## convert some vowels to long
#shouldbelongvowels = [u'ɑ',u'e',u'o',u'i',u'ɛ',u'ɔ',u'u',u'ɑ̃',u'ẽ',u'õ',u'ĩ',u'ɛ̃',u'ɔ̃',u'ũ']

#shouldbelongvowelsdict = {}
#for i,ipa in enumerate(list(shouldbelongvowels)):
    #shouldbelongvowelsdict[ipa] = ipa + u'ː'

#ipadict_cleaned = [(word,ipa.replace(u'longv',u'ː')) for word,ipa in ipadict_cleaned for longv in long_vowels]
#ipadict_cleaned = [(word , ' '.join([shouldbelongvowelsdict[ipachar] if ipachar in shouldbelongvowelsdict else ipachar for ipachar in ipa.split()   ])) for word,ipa in ipadict_cleaned ]
'''
ipadict_cleaned = list(set(ipadict_cleaned))

ipadict_cleaned_line = [word + '\t' + ipa for word,ipa in ipadict_cleaned if len(ipa) != 0]
with codecs.open(ipa_out_path + '.cleaned.txt', 'w','utf-8') as f:
    f.writelines(['\n'.join(ipadict_cleaned_line)])
'''
