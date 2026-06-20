lis = open('../text_data/23.Final.Lexicon.With.PZ.Unique.1.txt').read().splitlines()
new_lis = []
for word in lis:
	old = word		
	word = word.split('\t')
	if 'J' in word[0]:
		new_f = word[1].replace('J', 'z')
		entry = word[0] + '\t' + new_f
		new_lis.append(entry)
		new_lis.append(old)
	else:
		new_lis.append(old)
with open('../text_data/23.Final.Lexicon.With.PZ.Unique.2.txt', 'w') as outFile:
	 for lin in new_lis:
	 	 outFile.write(lin)
	 	 outFile.write('\n')
