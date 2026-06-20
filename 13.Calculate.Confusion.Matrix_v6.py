#source: https://books.google.ie/books?id=C-dDDwAAQBAJ&pg=PA152&lpg=PA152&dq=pd+crosstab+F1+score&source=bl&ots=j1ay3qq1Xu&sig=ACfU3U1nVYNzEwmm2GVXrdDekpj7VcPmJQ&hl=en&sa=X&ved=2ahUKEwib773qn_7oAhXkUhUIHeX4Bz8Q6AEwA3oECAsQAQ#v=onepage&q=pd%20crosstab%20F1%20score&f=false
import pandas as pd
from sklearn.metrics import classification_report
#from pandas_ml import ConfusionMatrix

text_file = open('/home/ayushi/Projects_2019/codemixed_analysis/Have-X/new/Picked.Lines.Manual3.txt').read().splitlines()
text_file = [tf for tf in text_file if 'zʰ' not in tf]
text_file = [tf.split('\t') for tf in text_file]



ph_f = ['pʰ', 'f']
J_z = ['J', 'z']

#list_ph_f = [tf for tf in text_file if len(tf) == 13 and tf[12] in ph_f]

#list_J_z = [tf for tf in text_file if len(tf) == 13 and tf[12] in J_z]
list_J = [pron for pron in text_file[1:77] if pron[8] in J_z]
list_P = [pron for pron in text_file[77:168] if pron[8] in ph_f]
list_z = [pron for pron in text_file[168:] if pron[8] in J_z]

pronunciation_P = [tf[8] for tf in list_P]
#pronunciation_P.append('pʰ')
pronunciation_J = [tf[8] for tf in list_J]
pronunciation_z = [tf[8] for tf in list_z]

def sift_pron(pron_X, var1, var2):
    sifted = [[], []]
    for var in pron_X:
        if var == var1:
           sifted[0].append(var)
        elif var == var2:
            sifted[1].append(var)
    if len(sifted[0]) > len(sifted[1]):
       maj = var1
    else:
        maj = var2
    return [maj] * len(pron_X)
maj_P = sift_pron(pronunciation_P, 'pʰ', 'f')
maj_J = sift_pron(pronunciation_J, 'J', 'z')
maj_z = sift_pron(pronunciation_z, 'J', 'z')
unboot_p = {'p':'pʰ', 's':'f', 'pʰ':'pʰ', 'f':'f'}
unboot_jz = {'c':'J', 's':'z', 'J':'J', 'z':'z', 'cʰ':'J', 'Jʰ':'J'}
def unbootstrap(lis, var):
	if var == 'P':
	   unboot_lis = unboot_p
	elif var == 'J' or var == 'z':
		 unboot_lis = unboot_jz

	for i, s in enumerate(lis):
		lis[i] = unboot_lis[s]
	return lis



def calculate_conf_mat(df_name, idx):
    df_P = [row[idx] for row in list_P]
    df_P = unbootstrap(df_P, 'P')
    #df_P = df_P + ['s']
    
    
    
    df_J = [row[idx] for row in list_J]
    df_J = unbootstrap(df_J, 'J')
    
    df_z = [row[idx] for row in list_z]
    df_z = unbootstrap(df_z, 'z')


    col_P = df_name + '_P'
    col_J = df_name + '_J'
    col_z = df_name + '_z'

    Cmp_df_P = {'correct': pronunciation_P, col_P : df_P}
    Cmp_df_J = {'correct': pronunciation_J, col_J : df_J}
    Cmp_df_z = {'correct': pronunciation_z, col_z : df_z}

    dafrm_P = pd.DataFrame(Cmp_df_P, columns=['correct', col_P])
    dafrm_J = pd.DataFrame(Cmp_df_J, columns=['correct', col_J])
    dafrm_z = pd.DataFrame(Cmp_df_z, columns=['correct', col_z])

    CF_P = pd.crosstab(dafrm_P['correct'], dafrm_P[col_P], rownames=['spk_pron'], colnames=[df_name])
    CF_J = pd.crosstab(dafrm_J['correct'], dafrm_J[col_J], rownames=['spk_pron'], colnames=[df_name])
    CF_z = pd.crosstab(dafrm_z['correct'], dafrm_z[col_z], rownames=['spk_pron'], colnames=[df_name])
    
    CR_P = classification_report(pronunciation_P, df_P)
    CR_J = classification_report(pronunciation_J, df_J)
    CR_z = classification_report(pronunciation_z, df_z)
    print(df_name)
    print('Confusion matrices:\n')
    print('P-words:\n', CR_P, '\n', 'J-words:\n', CR_J, '\n', 'z-words:\n', CR_z)
    return(CF_P, CF_J, CF_z)


phfcz_P, phfcz_J, phfcz_z = calculate_conf_mat('ph.f.c.z', 1)
print('P-words:\n', phfcz_P, '\n\n')
print('J-words:\n', phfcz_J, '\n\n')
print('z-words:\n', phfcz_z, '\n\n')

pfJz_P, pfJz_J, pfJz_z = calculate_conf_mat('p.f.J.z', 2)
print('P-words:\n', pfJz_P, '\n\n')
print('J-words:\n', pfJz_J, '\n\n')
print('z-words:\n', pfJz_z, '\n\n')


phfcs_P, phfcs_J, phfcs_z = calculate_conf_mat('ph.f.c.s', 3)
print('P-words:\n', phfcs_P, '\n\n')
print('J-words:\n', phfcs_J, '\n\n')
print('z-words:\n', phfcs_z, '\n\n')

phfJz_P, phfJz_J, phfJz_z = calculate_conf_mat('ph.f.J.z', 4)
print('P-words:\n', phfJz_P, '\n\n')
print('J-words:\n', phfJz_J, '\n\n')
print('z-words:\n', phfJz_z, '\n\n')

psJz_P, psJz_J, psJz_z = calculate_conf_mat('p.s.J.z', 5)
print('P-words:\n', psJz_P, '\n\n')
print('J-words:\n', psJz_J, '\n\n')
print('z-words:\n', psJz_z, '\n\n')



phfJs_P, phfJs_J, phfJs_z = calculate_conf_mat('ph.f.J.s', 6)
print('P-words:\n', phfJs_P, '\n\n')
print('J-words:\n', phfJs_J, '\n\n')
print('z-words:\n', phfJs_z, '\n\n')

'''
phsJz_P, phsJz_J, phsJz_z = calculate_conf_mat('ph.s.J.z', 12)
print('P-words:\n', phsJz_P, '\n\n')
print('J-words:\n', phsJz_J, '\n\n')
print('z-words:\n', phsJz_z, '\n\n')



pfJs_P, pfJs_J, pfJs_z = calculate_conf_mat('p.f.J.s', 3)
print('P-words:\n', pfJs_P, '\n\n')
print('J-words:\n', pfJs_J, '\n\n')
print('z-words:\n', pfJs_z, '\n\n')




pfcz_P, pfcz_J, pfcz_z = calculate_conf_mat('p.f.c.z', 7)
print('P-words:\n', pfcz_P, '\n\n')
print('J-words:\n', pfcz_J, '\n\n')
print('z-words:\n', pfcz_z, '\n\n')


pscs_P, pscs_J, pscs_z = calculate_conf_mat('p.s.c.s', 9)
print('P-words:\n', pscs_P, '\n\n')
print('J-words:\n', pscs_J, '\n\n')
print('z-words:\n', pscs_z, '\n\n')

phscz_P, phscz_J, phscz_z = calculate_conf_mat('ph.s.c.z', 10)
print('P-words:\n', phscz_P, '\n\n')
print('J-words:\n', phscz_J, '\n\n')
print('z-words:\n', phscz_z, '\n\n')

'''


def calculate_baseline(maj_X, pron_X, tag):
    Cmp_df_X = {'correct': pron_X, 'maj-BL' : maj_X}

    dafrm_X = pd.DataFrame(Cmp_df_X, columns=['correct', 'maj-BL'])
    CF_X = pd.crosstab(dafrm_X['correct'], dafrm_X['maj-BL'], rownames=['spk_pron'], colnames=['maj-BL'])
    
    CR_X = classification_report(pron_X, maj_X)
    
    print('Confusion matrices:\n')
    print(tag,':\n', CR_X)
    return(CF_X)
baseline_P = calculate_baseline(maj_P, pronunciation_P, 'P-words')
print(baseline_P)
baseline_J = calculate_baseline(maj_J, pronunciation_J, 'J-words')
print(baseline_J)
baseline_z = calculate_baseline(maj_z, pronunciation_z, 'z-words')
print(baseline_z)

'''
p.f.J.z, 1
p.f.J.s, 2
ph.s.J.s, 3
ph.f.c.s, 4
ph.f.J.z, 5
p.f.c.z, 6
p.s.J.z, 7
p.s.c.s, 8
ph.s.c.z, 9
ph.f.J.s, 10
ph.s.J.z, 11
'''
