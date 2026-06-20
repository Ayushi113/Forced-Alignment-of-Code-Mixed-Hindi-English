full_lex = open('../text_data_II/44.Complete.Lexicon.Final.txt').read().splitlines()
full_wordList = [lex.split('\t') for lex in full_lex]

eng_lex = open('../text_data/45.New.EngWords.Espeak.Rerun.txt').read().splitlines()
eng_wordList = [eng.split('\t') for eng in eng_lex]
Ambiguous = open('../text_data/46.New.Part.H.Part.E.Espeak.txt').read().splitlines()
Ambig_Words = [wd.split('\t')[0].lower() for wd in Ambiguous]
eng_wordList = [eng for eng in eng_wordList if eng[0].lower() not in Ambig_Words]

EngPhones = []
AllPhones = []
for wd in eng_wordList:
	pron = wd[1].split(' ')
	for pr in pron:
		if pr not in EngPhones:
		   EngPhones.append(pr)
		else:
			continue

for wdf in full_wordList:
	pronf = wdf[1].split(' ')
	for prf in pronf:
		if prf not in AllPhones:
		   AllPhones.append(prf)
		else:
			continue
EngW = []
for wd in full_wordList:
	pronf = wd[1].split(' ')
	print(pronf, 'he')
	for idx, pr in enumerate(pronf):
		if pr not in EngPhones:
		   pronf[idx] = 'sp'
		else:
			continue
	print(pronf)
	new_lex = '\t'.join([wd[0], ' '.join(pronf)])	
	EngW.append(new_lex)
with open('../text_data_II/44.Complete.Lexicon.ENG-W.txt', 'w') as outFile:
	 for lex in EngW:
	 	 outFile.write(lex)
	 	 outFile.write('\n')
		
