WithIDs = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/18.Espeak.With.ID.txt').read().splitlines()
SourceLexicon = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/18.Full.Lexicon.Devnagri.Roman.txt').read().splitlines()

WithIDs = {word.split('\t')[0]:word.split('\t')[1] for word in WithIDs}
SourceLexicon = {word.split('\t')[0]:word.split('\t')[1] for word in SourceLexicon}
SpaceSource = {word.replace(' ', ''):word for word in SourceLexicon.values()}
OutLex = []
for idx, sent in WithIDs.items():
	sent = sent.split(' ')
	for wd in sent:
		if wd in SpaceSource.keys():
			result = wd + '\t' + SpaceSource[wd]
			OutLex.append(result)
with open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/18.Montreal.Lexicon.txt', 'w') as outFile:
	for res in OutLex:
		outFile.write(res)
		outFile.write('\n')