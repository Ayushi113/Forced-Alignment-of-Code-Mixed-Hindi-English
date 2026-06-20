kaldi_data = open('/home/ayushi/Projects_2018/codemixed_ASR/modifications_2018/scripts/mod_data_check.txt').read().splitlines()
eng2arpa = open('/home/ayushi/Projects_2018/codemixed_ASR/modifications_2018/scripts/EngWords_IPA.txt').read().splitlines()

arpa2wx = open('/home/ayushi/Projects_2018/codemixed_ASR/modifications_2018/scripts/arpa2wx.txt').read().splitlines()
arpa2wx = [lin.split('\t') for lin in arpa2wx]

dict_arpa2wx = {}
for line in arpa2wx:
    k, v = line[0], line[1]
    dict_arpa2wx[k.strip()] = v.strip()



eng2arpa = [lin.split(' ') for lin in eng2arpa]
eng2arpa_words = [lin[0] for lin in eng2arpa]
eng2arpa_IPA = [lin[1:] for lin in eng2arpa]
ewords_IPA = dict(zip(eng2arpa_words, eng2arpa_IPA))
modified_sent = []
#print ewords_IPA

for line in kaldi_data:
        ID = line.split('\t')[0]
	line = line.split('\t')[1:]
        line = line[0].split(' ')
	for ind, word in enumerate(line):
		if word.startswith('_') and word.endswith('_') == True:
                   word = word.translate(None, '_')
                   if word in ewords_IPA.keys():
                      IPA_trans = ewords_IPA[word]
                      WX_trans = ''.join([dict_arpa2wx[char] for char in IPA_trans])
                      print word, "before:", line
                      line[ind] = WX_trans
                      print "after:", line
        line = ID + '\t' + ' '.join(line)
        modified_sent.append(line)

with open('data_ALL.txt', 'wb') as outfile:
	 for lin in modified_sent:
	 	 outfile.write(lin)
	 	 outfile.write('\n')








