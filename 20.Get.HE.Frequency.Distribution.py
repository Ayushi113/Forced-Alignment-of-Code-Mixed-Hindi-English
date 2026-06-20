from itertools import groupby
import collections

#Normalization: =LOG10(B3/SUM($B$1:$B$54)*1000000)
complete_lex = open('../text_data/44.Complete.Lexicon.Final.txt').read().splitlines()
english_lex = open('../text_data/45.New.EngWords.Espeak.txt').read().splitlines()
ambig_lex = open('../text_data/46.New.Part.H.Part.E.Espeak.txt').read().splitlines()

source_text = open('../text_data/40.To.TextGrids.Var-free.txt').read().splitlines()


complete_lex_orth = {lex.split('\t')[0]:lex.split('\t')[1] for lex in complete_lex if lex != ''}
#english_lex_orth = list(set([lex.split('\t')[0] for lex in english_lex if lex != '']))
english_orth_pron = {lex.split('\t')[0]:lex.split('\t')[1] for lex in english_lex if lex != ''}
ambig_orth_pron = {lex.split('\t')[0]:lex.split('\t')[1] for lex in ambig_lex if lex != ''}
#english_pron = [lex.split('\t')[1]]
source_sents = [line.split('\t')[1] for line in source_text]

eng_words = []
hin_words = []
ambig_words = []
eng_phonemes = []
hindi_phonemes = []


for sent in source_sents:
    sent = sent.split(' ')
    for wd in sent:
        if wd in english_orth_pron.keys() and wd not in ambig_orth_pron.keys():
           eng_words.append(wd)
        elif wd not in english_orth_pron.keys():
             if wd in complete_lex_orth.keys():
                 hin_words.append(wd)
             elif wd not in complete_lex_orth:
                   print(wd, 'not in lex')

#print(len(set(eng_words)))
#print(len(eng_words))
#exit(0)
for sent in source_sents:
    sent = sent.split(' ')
    for wd in sent:
        #wd_pron = complete_lex_orth[wd].strip().split(' ')
        if wd in english_orth_pron.keys():
           wd_pron = complete_lex_orth[wd].strip().split(' ')
           for ph in wd_pron:
               eng_phonemes.append(ph)
           #print(wd)
           continue
        elif wd not in english_orth_pron.keys():
             if wd in complete_lex_orth.keys():
                wd_pron = complete_lex_orth[wd].strip().split(' ')
                for ph in wd_pron:
                    hindi_phonemes.append(ph)
             elif wd not in complete_lex_orth:
                  print(wd, 'not in lex')


##print(len(list(set(eng_words))))

#frequency_eng = {key: len(list(group)) for key, group in groupby(eng_words)}
frequency_eng = collections.Counter(eng_words)
frequency_hin = collections.Counter(hin_words)

frequency_eng_phones = collections.Counter(eng_phonemes)
frequency_hindi_phones = collections.Counter(hindi_phonemes)


frequency_eng = {k: v for k, v in sorted(frequency_eng.items(), key=lambda item: item[1])}
frequency_hin = {k: v for k, v in sorted(frequency_hin.items(), key=lambda item: item[1])}

frequency_eng_phones = {k: v for k, v in sorted(frequency_eng_phones.items(), key=lambda item: item[1])}
frequency_hindi_phones = {k: v for k, v in sorted(frequency_hindi_phones.items(), key=lambda item: item[1])}
#exit(0)
#frequency_phones = {key: len(list(group)) for key, group in groupby(phonemes)}

with open('../text_data/47.EngWords.Distribution.txt', 'w') as f:
     f.write('The number of tokens is:')
     f.write(str(len(eng_words)))
     f.write('\nThe number of types is:')
     f.write(str(len(set(eng_words))))
     f.write('\n')
     for key, value in frequency_eng.items():
         f.write('%s:%s\n' % (key, value))

with open('../text_data/47.HinWords.Distribution.txt', 'w') as f:
     f.write('The number of tokens is:')
     f.write(str(len(hin_words)))
     f.write('\nThe number of types is:')
     f.write(str(len(set(hin_words))))
     f.write('\n')
     for key, value in frequency_hin.items():
         f.write('%s:%s\n' % (key, value))

with open('../text_data/48.Eng.Phones.Distribution.txt', 'w') as f:
     f.write('The number of tokens is:')
     f.write(str(len(eng_phonemes)))
     f.write('\nThe number of types is:')
     f.write(str(len(set(eng_phonemes))))
     f.write('\n')
     for key, value in frequency_eng_phones.items():
         f.write('%s:%s\n' % (key, value))

with open('../text_data/48.Hin.Phones.Distribution.txt', 'w') as f:
     f.write('The number of tokens is:')
     f.write(str(len(hindi_phonemes)))
     f.write('\nThe number of types is:')
     f.write(str(len(set(hindi_phonemes))))
     f.write('\n')
     for key, value in frequency_hindi_phones.items():
         f.write('%s:%s\n' % (key, value))

#print(frequency_eng)
##print(len(list(eng_words)))
