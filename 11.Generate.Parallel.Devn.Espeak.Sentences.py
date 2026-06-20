## Reading lexicon and DevnWithID file:
directory = '/home/ayushi/Projects_2019/codemixed_analysis/text_data/'
lexicon = '23.PBCM.Full.Rom.Dev.Diacritic.Lexicon.txt'
WXDevnID = '07.Devnagri.With.ID.Normed_PG_Numerals.txt'

LexList = open(directory + lexicon).read().splitlines()
CorpList = open(directory + WXDevnID).read().splitlines()

LexList = [item.split('\t') for item in LexList]
LexDict = {item[0]:item[1] for item in LexList}
CorpList = [item.split('\t') for item in CorpList]
DevnIDPairs = {item[0]:item[1] for item in CorpList}

CorpFinal = []
for idx, dev in DevnIDPairs.items():
    dev = dev.split(' ')
    dev = [d.lower() for d in dev]
    devPron = []
    for wd in dev:
        if wd in LexDict.keys():
           wdPron = ''.join((LexDict[wd]).split(' '))
           devPron.append(wdPron)
        else:
           print(wd, "--not in Dict")
           wdPron = 'XXX'
           devPron.append(wdPron)
          
    IdDevnPron = idx + '\t' + ' '.join(devPron)
    CorpFinal.append(IdDevnPron)
with open(directory + 'Parallel.Devn.Espeak.WithID.Cleaned.Diacritics.txt', 'wb') as outfile:
	for seq in CorpFinal:
		outfile.write(seq.encode())
		outfile.write('\n'.encode())
print(CorpFinal[0:10])
