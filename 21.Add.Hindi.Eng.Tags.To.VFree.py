var_free_lex = open('../text_data/38.Variant-free.txt').read().splitlines()
english_lex = open('../text_data/19.English.Words.Rom.Dev.txt').read().splitlines()

#1. Remove homophones:
var_free_dict = {vf.split('\t')[0]:vf.split('\t')[1] for vf in var_free_lex}
english_lex_pron = {eng.split('\t')[1].replace(' ', ''):eng.split('\t')[1] for eng in english_lex if eng != ''}

def convert_to_latest(pron):
	#Fix f/p = P:
    pron = pron.replace('f', 'P').replace('pʰ', 'P')
    #Fix R:
    pron = pron.replace('r', 'ɾ').replace('ɹ', 'ɾ')    
    #Fix diacritics:
    pron = pron.replace('.','4').replace('̃', '3').replace('ː', '2').replace('̪', '1')
    #Fix j = y:
    pron = pron.replace('j','y')
    #Fix ʤ = J:
    pron = pron.replace('ʤ', 'J')

    return(pron)

latest_pron_eng  = list(set([convert_to_latest(wd) for wd in english_lex_pron.keys()]))

Corrected_EngWords = []
trouble = []
for corrected in latest_pron_eng:
	potential = [corrected + '_' + str(i) for i in range(1, 5)]
	if corrected in var_free_dict.keys():
	   new_entry = [corrected, var_free_dict[corrected], 'E']
	   Corrected_EngWords.append(new_entry)
	elif corrected not in var_free_dict.keys():
		 couldBJ = [cor for cor in potential if cor in var_free_dict.keys()]
		 if len(couldBJ) != 0:
		 	for cbj in couldBJ:
		 		new_entry = [cbj, var_free_dict[cbj], 'E']
		 		Corrected_EngWords.append(new_entry)
		 elif len(couldBJ) == 0:
		 	  trouble.append(corrected)

Corrected_EngWords = sorted(Corrected_EngWords)

with open('../text_data/39.Latest.Pron.EngWords.txt', 'w') as outFile:
	 for wd in Corrected_EngWords:
	 	 outFile.write('\t'.join(wd))
	 	 outFile.write('\n')
	 outFile.write('\n\n')
	 for tb in trouble:
	 	 outFile.write(tb+'=trouble')
	 	 outFile.write('\n')

    


		 
		 	



