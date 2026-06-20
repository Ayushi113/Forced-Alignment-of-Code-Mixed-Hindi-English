Hin_Wordlist = open('../text_data/42.Hindi.Wordlist_PG.txt').read().splitlines()
Eng_Wordlist = open('../text_data/43.English.Wordlist_PG.txt').read().splitlines()
Ambig_Wordlist = open('../text_data/46.Part.H.Part.E.txt').read().splitlines()

Complete_Lex = open('../text_data/44.Complete.Lexicon.Final.txt').read().splitlines()
var_free_dict = {vf.split('\t')[0]:vf.split('\t')[1] for vf in Complete_Lex}

Eng_Amb_Wordlist = list(set(Eng_Wordlist + Ambig_Wordlist))
Ambig_Espeak = {amb.split('\t')[1].replace(' ', ''):amb.split('\t')[1] for amb in Ambig_Wordlist if amb != ''}
EngAmb_Espeak = {eng.split('\t')[1].replace(' ', ''):eng.split('\t')[1] for eng in Eng_Amb_Wordlist if eng != ''}
print(EngAmb_Espeak)

def convert_to_latest(pron):
    #Fix f/p = P:
    pron = pron.replace('f', 'f').replace('pʰ', 'f')
    #Fix R:
    pron = pron.replace('r', 'ɾ').replace('ɹ', 'ɾ')    
    #Fix diacritics:
    pron = pron.replace('.','4').replace('̃', '3').replace('ː', '2').replace('̪', '1')
    #Fix j = y:
    pron = pron.replace('j','y')
    #Fix ʤ = J:
    pron = pron.replace('ʤ', 'J')
    #Fix artifact:
    pron = pron.replace('ɔ2', 'ɔ')

    return(pron)

latest_pron_eng = list(set([convert_to_latest(wd) for wd in EngAmb_Espeak.keys()]))
latest_pron_amb = list(set([convert_to_latest(wd) for wd in Ambig_Espeak.keys()]))

# Creating the new 45.

trouble_Eng = []
trouble_Amb = []

Corrected_EngWords = []
Corrected_AmbWords = []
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
               trouble_Eng.append([corrected])
               ### Can these words be deleted, because no such forms are actually present 
               #anymore?
print(trouble_Eng)

for corrected_Amb in latest_pron_amb:
    potential_Amb = [corrected_Amb + '_' + str(i) for i in range(1, 5)]
    if corrected_Amb in var_free_dict.keys():
       new_entry_Amb = [corrected_Amb, var_free_dict[corrected_Amb], 'Amb']
       Corrected_AmbWords.append(new_entry_Amb)
    elif corrected_Amb not in var_free_dict.keys():
         couldBJ_Amb = [cor for cor in potential_Amb if cor in var_free_dict.keys()]
         if len(couldBJ_Amb) != 0:
             for cbj in couldBJ_Amb:
                 new_entry_Amb = [cbj, var_free_dict[cbj], 'Amb']
                 Corrected_AmbWords.append(new_entry_Amb)
         elif len(couldBJ_Amb) == 0:
               trouble_Amb.append(corrected_Amb)


Corrected_EngWords = sorted(Corrected_EngWords)
Corrected_AmbWords = sorted(Corrected_AmbWords)

### FILE CREATED USING AMBIG + ENG WORDS SO THAT CHOPPING CODE DOESN'T CHANGE
with open('../text_data/45.New.EngWords.Espeak.txt', 'w') as outFile1:
     for wd in Corrected_EngWords:
          outFile1.write('\t'.join(wd))
          outFile1.write('\n')
     #outFile1.write('\n\n')
     #for tb in trouble_Eng:
     #     outFile1.write('\t'.join(tb))#+'=trouble')
     #     outFile1.write('\n')

### FILE CREATED USING AMBIG onlY WORDS SO THAT POST-HOC MANUAL WORK IS LESS
with open('../text_data/46.New.Part.H.Part.E.Espeak.txt', 'w') as outFile2:
     for wd in Corrected_AmbWords:
          outFile2.write('\t'.join(wd))
          outFile2.write('\n')
     #outFile2.write('\n\n')
     #for tb in trouble_Amb:
     #     outFile2.write('\t'.join(tb))#+'=trouble')
     #     outFile2.write('\n')