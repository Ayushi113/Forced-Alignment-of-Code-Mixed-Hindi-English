Zeroes = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/17.Corrected.Espeak.Devn.With.SpellCheck.txt').read().splitlines()
HinEngTags = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/English.Words.Only.txt').read().splitlines()
Zeroes = [line.split('\t') for line in Zeroes]
HinEngTags = [line.split('\t') for line in HinEngTags]
SecondPass = open('/home/ayushi')

ZeroDic = {word[0]:word[1:] for word in Zeroes}
heDic = {word[0]:word[1] for word in HinEngTags}
ZeroFile = []
for word, val in ZeroDic.items():
	if word in heDic.keys():
		val.append('E')
		print(val)
		ZeroFile.append('\t'.join([word + '\t' + '\t'.join(val)]))		
	else:
		val.append('0')
		ZeroFile.append('\t'.join([word + '\t' + '\t'.join(val)]))
with open('../text_data/AllZeros.txt', 'w') as outfile:
	 for of in ZeroFile:
	 	 outfile.write(of)
	 	 outfile.write('\n')
	 	 