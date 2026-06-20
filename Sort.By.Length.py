ToSort = open('../text_data/08.Tokenized.PBCM.Normed.txt').read().splitlines()
WordLength = [[word, len(word)] for word in ToSort]

Sorted = sorted(WordLength, key = lambda x: x[1], reverse=True)

with open('../text_data/Normed.With.Length.txt', 'w') as outFile:
	 for so in Sorted:
	 	so = map(str, so)
	 	so = '\t'.join(so)
	 	outFile.write(so)
	 	outFile.write('\n')