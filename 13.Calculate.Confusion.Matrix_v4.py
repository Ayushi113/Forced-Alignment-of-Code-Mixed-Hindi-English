#source: https://books.google.ie/books?id=C-dDDwAAQBAJ&pg=PA152&lpg=PA152&dq=pd+crosstab+F1+score&source=bl&ots=j1ay3qq1Xu&sig=ACfU3U1nVYNzEwmm2GVXrdDekpj7VcPmJQ&hl=en&sa=X&ved=2ahUKEwib773qn_7oAhXkUhUIHeX4Bz8Q6AEwA3oECAsQAQ#v=onepage&q=pd%20crosstab%20F1%20score&f=false
import pandas as pd
from sklearn.metrics import classification_report
#from pandas_ml import ConfusionMatrix

text_file = open('/home/ayushi/Projects_2019/codemixed_analysis/Have-X/new/Picked.Lines.Manual.txt').read().splitlines()
text_file = [tf for tf in text_file if 'zʰ' not in tf]
text_file = [tf.split('\t') for tf in text_file]



ph_f = ['pʰ', 'f']
J_z = ['J', 'z']

#list_ph_f = [tf for tf in text_file if len(tf) == 13 and tf[12] in ph_f]

#list_J_z = [tf for tf in text_file if len(tf) == 13 and tf[12] in J_z]
list_J = [pron for pron in text_file[1:97] if pron[12] in J_z] 
list_P = [pron for pron in text_file[97:194] if pron[12] in ph_f]
list_z = [pron for pron in text_file[194:] if pron[12] in J_z] 

pronunciation_P = [tf[12] for tf in list_P]
pronunciation_J = [tf[12] for tf in list_J]
pronunciation_z = [tf[12] for tf in list_z]


def calculate_conf_mat(df_name, idx):
    df_P = [row[idx] for row in list_P]
    df_J = [row[idx] for row in list_J]
    df_z = [row[idx] for row in list_z]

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


pfJz_P, pfJz_J, pfJz_z = calculate_conf_mat('p.f.J.z', 1)
print('P-words:\n', pfJz_P, '\n\n')
print('J-words:\n', pfJz_J, '\n\n')
print('z-words:\n', pfJz_z, '\n\n')

pfJs_P, pfJs_J, pfJs_z = calculate_conf_mat('p.f.J.s', 2)
print('P-words:\n', pfJs_P, '\n\n')
print('J-words:\n', pfJs_J, '\n\n')
print('z-words:\n', pfJs_z, '\n\n')

phsJs_P, phsJs_J, phsJs_z = calculate_conf_mat('ph.s.J.s', 3)
print('P-words:\n', phsJs_P, '\n\n')
print('J-words:\n', phsJs_J, '\n\n')
print('z-words:\n', phsJs_z, '\n\n')

phfcs_P, phfcs_J, phfcs_z = calculate_conf_mat('ph.f.c.s', 4)
print('P-words:\n', phfcs_P, '\n\n')
print('J-words:\n', phfcs_J, '\n\n')
print('z-words:\n', phfcs_z, '\n\n')

phfJz_P, phfJz_J, phfJz_z = calculate_conf_mat('ph.f.J.z', 5)
print('P-words:\n', phfJz_P, '\n\n')
print('J-words:\n', phfJz_J, '\n\n')
print('z-words:\n', phfJz_z, '\n\n')

pfcz_P, pfcz_J, pfcz_z = calculate_conf_mat('ph.f.c.z', 6)
print('P-words:\n', pfcz_P, '\n\n')
print('J-words:\n', pfcz_J, '\n\n')
print('z-words:\n', pfcz_z, '\n\n')

psJz_P, psJz_J, psJz_z = calculate_conf_mat('p.s.J.z', 7)
print('P-words:\n', psJz_P, '\n\n')
print('J-words:\n', psJz_J, '\n\n')
print('z-words:\n', psJz_z, '\n\n')

pscs_P, pscs_J, pscs_z = calculate_conf_mat('p.s.c.s', 8)
print('P-words:\n', pscs_P, '\n\n')
print('J-words:\n', pscs_J, '\n\n')
print('z-words:\n', pscs_z, '\n\n')

phscz_P, phscz_J, phscz_z = calculate_conf_mat('ph.s.c.z', 9)
print('P-words:\n', phscz_P, '\n\n')
print('J-words:\n', phscz_J, '\n\n')
print('z-words:\n', phscz_z, '\n\n')

phfJs_P, phfJs_J, phfJs_z = calculate_conf_mat('ph.f.J.s', 10)
print('P-words:\n', phfJs_P, '\n\n')
print('J-words:\n', phfJs_J, '\n\n')
print('z-words:\n', phfJs_z, '\n\n')

phsJz_P, phsJz_J, phsJz_z = calculate_conf_mat('ph.s.J.z', 11)
print('P-words:\n', phsJz_P, '\n\n')
print('J-words:\n', phsJz_J, '\n\n')
print('z-words:\n', phsJz_z, '\n\n')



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