import numpy as np
import os
import collections
# Experiment only to be done for CoM-W, Hin-W and Eng-W

Train_HIN = '../For.Pamir.Exp.I/5_Experiments/HIN-W/'
Train_ENG = '../For.Pamir.Exp.I/5_Experiments/ENG-W/'
Complete_Lex = open('../text_data_II/44.Complete.Lexicon.Final.txt').read().splitlines()
Lex_Dict = {lex.split('\t')[0].lower():lex.split('\t')[1] for lex in Complete_Lex}

Gold_Info = open('../text_data_II/Info_Files/Gold-w-CoM-W_Embedded_Info.txt').read().splitlines()
MFA_Info = open('../text_data_II/Info_Files/Embedded_CoM-W_Info.txt').read().splitlines()

vowels = ['a','a3','ɪ','ə','e','e3','i','u','ʊ','o3','o','ɛ','i3','ɔ','ɛ3','u3','ɔ3']
consonants = ['j','z','c','n','s','ɾ','f','ŋ','ɡ','h','ʋ','k','kʰ','l','m','n2','p','y','t1','d1','ʈ','b','ɖ','ʃ','ʈʰ','bʰ','t12','t1ʰ','d1ʰ','ɾ4','Jʰ','p2','ʂ','m2','s2','ɡ2','d12','ɳ','k2','c2','l2','ɖ2','t2','ɡʰ','ɾ2','h2','ɖʰ','ɲ','cʰ','ʈ2','J2','z2','ʈʰ2','b2','q','x','y2']

Grid_HIN = [fil for fil in os.listdir(Train_HIN) if fil.endswith('.TextGrid')]
Grid_ENG = [fil for fil in os.listdir(Train_ENG) if fil.endswith('.TextGrid')]

def get_PhoneFreq(train_dir):
    freq_phone = []
    for fil in train_dir:
        word = fil.split('_')[5:7]
        if word[-1] == 'HIN.TextGrid' or word[-1] == 'ENG.TextGrid':
           word = word[0]
        else:
            word = '_'.join(word)

        if word == '<unk>':
           continue
        else:
            word_pron = Lex_Dict[word].split(' ')
            for ph in word_pron:
                freq_phone.append(ph.lower())
    return(freq_phone)

HIN_PhoneList = get_PhoneFreq(Grid_HIN)
ENG_PhoneList = get_PhoneFreq(Grid_ENG)

HIN_PhoneFreq = collections.Counter(HIN_PhoneList)
ENG_PhoneFreq = collections.Counter(ENG_PhoneList)
print('Hindi:')
for i in sorted(HIN_PhoneFreq.keys()):
    print(i)
print('English:')
for i in sorted(ENG_PhoneFreq.keys()):
    print(i)

exit(0)
def add_fields(info_file, typeTrain):
    new_fil = []
    for line in info_file:
        line = line.split('\t')
        phone = line[2]
        '''
        if phone not in ENG_PhoneFreq.keys():
           print(phone)
        '''
        
        freq_hin = round(np.log10(HIN_PhoneFreq[phone]), 2)
        freq_eng = ''
        freq_hin = ''
        freq_rel = ''
        left = ''
        right = ''
        if typeTrain == 'HIN-W':
           freq_eng = 'NA'
           freq_hin = round(np.log10(HIN_PhoneFreq[phone]), 2)
           freq_rel = 'NA'
        elif typeTrain == 'ENG-W':
             freq_eng = round(np.log10(ENG_PhoneFreq[phone]), 2)
             freq_hin = 'NA'
             freq_rel = 'NA'
        elif typeTrain == 'CoM-W':
             freq_eng = round(np.log10(ENG_PhoneFreq[phone]), 2)
             freq_hin = round(np.log10(HIN_PhoneFreq[phone]), 2)
             freq_rel = round(np.log10(ENG_PhoneFreq[phone]/HIN_PhoneFreq[phone]), 2)
        line.insert(7, freq_eng)
        line.insert(8, freq_hin)
        line.insert(9, freq_rel)


        if line[5] in vowels:
           left = 'V_'
        elif line[5] in consonants:
             left = 'C_'
        elif line[5] == '#':
             left = '#_'
        line.insert(10, left)

        if line[6] in vowels:
           right = '_V'
        elif line[6] in consonants:
             right = '_C'
        elif line[6] == '#':
             right = '_#'
        line.insert(11, right)

        new_fil.append(line)
    return(new_fil)

Update_Gold = add_fields(Gold_Info[1:], 'CoM-W')
Update_MFA = add_fields(MFA_Info[1:], 'CoM-W')

title = 'LeftB	RightB	Phone	PrevPhWithin	NextPhWithin	PrevPhAcross	NextPhAcross	FreqEng	FreqHin	FreqRel	LBnD	RBnD	Word	Index	TextGrid'
with open('../text_data_II/Info_Files_WordTrain/Embedded/CoM-W_Gold_Embedded.txt', 'w') as outFile:
	 outFile.write(title)
	 outFile.write('\n')
	 for line in Update_Gold:
	 	 line = [str(val) for val in line]
	 	 outFile.write('\t'.join(line))
	 	 outFile.write('\n')


with open('../text_data_II/Info_Files_WordTrain/Embedded/CoM-W_MFA_Embedded.txt', 'w') as outFile:
	 outFile.write(title)
	 outFile.write('\n')
	 for line in Update_MFA:
	 	 line = [str(val) for val in line]
	 	 outFile.write('\t'.join(line))
	 	 outFile.write('\n')



