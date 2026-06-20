import re
complete_lex = open('../text_data/44.Complete.Lexicon.Final.txt').read().splitlines()
hin_words = open('../text_data/42.Hindi.Wordlist.txt').read().splitlines()
eng_words = open('../text_data/43.English.Wordlist.txt').read().splitlines()

def convert_to_latest(pron):
	#Fix f/p = f:
    pron = pron.replace('f', 'f').replace('pʰ', 'f')
    #Fix R:
    pron = pron.replace('r', 'ɾ').replace('ɹ', 'ɾ')    
    #Fix diacritics:
    pron = pron.replace('.','4').replace('̃', '3').replace('ː', '2').replace('̪', '1')
    #Fix j = y:d
    pron = pron.replace('j','y')
    #Fix ʤ = J:
    pron = pron.replace('ʤ', 'J')

    return(pron)

hin_prons = [[convert_to_latest(hwd.split('\t')[1]).replace(' ',''), convert_to_latest(hwd.split('\t')[1])] for hwd in hin_words if hwd != '']
eng_prons = [[convert_to_latest(ewd.split('\t')[1]).replace(' ',''), convert_to_latest(ewd.split('\t')[1])] for ewd in eng_words if ewd != '']

hin_wordlist = [hin[0] for hin in hin_prons]
eng_wordlist = [eng[0] for eng in eng_prons]

combined_hin_eng = hin_wordlist + eng_wordlist
complete_lex_words = [wd.split('\t')[0] for wd in complete_lex]
complete_lex_words = [re.sub(r'_\d', '', wd) for wd in complete_lex_words]

only_in_hin = []
only_in_eng = []
not_in_both = []

for hp in hin_wordlist:
	if hp not in complete_lex_words:
	   only_in_hin.append(hp)	

for ep in eng_wordlist:
	if ep not in complete_lex_words:
	   only_in_eng.append(ep)

for clw in complete_lex_words:
	if clw not in combined_hin_eng:
	   not_in_both.append(clw)

with open('Not.In.Either.txt', 'w') as outFile1:
	 for clw in not_in_both:
	 	 outFile1.write(clw)
	 	 outFile1.write('\n')

with open('Only.In.Hindi.txt', 'w') as outFile2:
	 for hin in only_in_hin:
	 	 outFile2.write(hin)
	 	 outFile2.write('\n')

with open('Only.In.English.txt', 'w') as outFile3:
	 for eng in only_in_eng:
	 	 outFile3.write(eng)
	 	 outFile3.write('\n')

print(len(list(set(complete_lex_words))), len(list(set(hin_wordlist))), len(list(set(eng_wordlist))))