import operator, sys

## why is it titled out-path? ##
lines = open('../text_data/14.Corrected.Parallel.Devnagri.Espeak.txt').read().splitlines()

cleaning_rules = open('../text_data/15.Cleaning.Rules.txt').read().splitlines()
cleaning_rules = [lin.rstrip('\n').split('\t') for lin in cleaning_rules]

cleaning_rules = {d[0]:d[1] for d in cleaning_rules}
ipadict_cleaned = [tuple(i.rstrip('\n\r').split('\t')) for i in lines]
print(len(ipadict_cleaned))
newPron = []
def ReplaceDict(ortho, ipa):
    cleaned_ipa = []
    ipa = ipa.replace("ˈ", "")
    ipa = ipa.replace("ˌ", "")
    ipa = ipa.split(' ')
    
    for phs in range(len(ipa)):
        phon_sequence = ipa[phs]
        if phon_sequence not in cleaning_rules.keys():
           cleaned_ipa.append(phon_sequence)
        elif phon_sequence in cleaning_rules.keys():
             for err in cleaning_rules.keys():
                 if phon_sequence == err:
                    corrected_ph = cleaning_rules[err]
                    cleaned_ipa.append(corrected_ph)
    return ' '.join(cleaned_ipa)


newPronu = ReplaceDict('प्रेजिडेंट','p ɾ e ɟ ɪ ɖ ɛ̃ː s')

with open('../text_data/16.Firstpass.Devnagri.Espeak.txt', 'w') as myfile:
     for oi_pair in ipadict_cleaned:
         correct_pron = ReplaceDict(oi_pair[0], oi_pair[1])
         toFile = [oi_pair[0], correct_pron]
         print('Writing to file..')
         print(toFile,'\n')
         myfile.write('\t'.join(toFile) + '\n')

 
