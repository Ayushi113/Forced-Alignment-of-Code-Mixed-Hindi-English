hin_words = open('../text_data/20.LatestPron.Hindi.In.Devn.Updated.Removed.Ambig.txt').read().splitlines()
eng_words = open('../text_data/19.English.Words.Rom.Dev.txt').read().splitlines()

def convert_to_latest(pron):
	#Fix f/p = f:
    pron = pron.replace('f', 'f').replace('pʰ', 'f')
    #Fix R:
    pron = pron.replace('r', 'ɾ').replace('ɹ', 'ɾ')    
    #Fix diacritics:
    pron = pron.replace('.','4').replace('̃', '3').replace('ː', '2').replace('̪', '1')
    #Fix j = y:
    pron = pron.replace('j','y')
    #Fix ʤ = J:
    pron = pron.replace('ʤ', 'J')

    return(pron)

hin_prons = [[convert_to_latest(hwd.split('\t')[1]).replace(' ',''), convert_to_latest(hwd.split('\t')[1])] for hwd in hin_words if hwd != '']
eng_prons = [[convert_to_latest(ewd.split('\t')[1]).replace(' ',''), convert_to_latest(ewd.split('\t')[1])] for ewd in eng_words if ewd != '']

updated_hin_wordlist = [hin[0] for hin in hin_prons]
updated_eng_wordlist = [eng[0] for eng in eng_prons]

ambiguous_wordlist = [wd for wd in updated_eng_wordlist if wd in updated_hin_wordlist]
for x in sorted(list(set(ambiguous_wordlist))):
	print(x.replace('', ' ').strip())