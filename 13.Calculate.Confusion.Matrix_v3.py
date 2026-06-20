#source: https://books.google.ie/books?id=C-dDDwAAQBAJ&pg=PA152&lpg=PA152&dq=pd+crosstab+F1+score&source=bl&ots=j1ay3qq1Xu&sig=ACfU3U1nVYNzEwmm2GVXrdDekpj7VcPmJQ&hl=en&sa=X&ved=2ahUKEwib773qn_7oAhXkUhUIHeX4Bz8Q6AEwA3oECAsQAQ#v=onepage&q=pd%20crosstab%20F1%20score&f=false
import pandas as pd
from sklearn.metrics import classification_report
#from pandas_ml import ConfusionMatrix

text_file = open('/home/ayushi/Projects_2019/codemixed_analysis/Have-X/new/Picked.Lines.Manual.txt').read().splitlines()
text_file = [tf for tf in text_file if 'zʰ' not in tf]
text_file = [tf.split('\t') for tf in text_file]


ph_f = ['pʰ', 'f']
J_z = ['J', 'z']

list_ph_f = [tf for tf in text_file if len(tf) == 13 and tf[12] in ph_f]
list_J_z = [tf for tf in text_file if len(tf) == 13 and tf[12] in J_z]
pronunciation_phf = [tf[12] for tf in list_ph_f]
pronunciation_Jz = [tf[12] for tf in list_J_z]


def calculate_conf_mat(df_name, idx):
    df_phf = [row[idx] for row in list_ph_f]
    df_Jz = [row[idx] for row in list_J_z]
    col_phf = df_name + '_phf'
    col_Jz = df_name + '_Jz'

    Cmp_df_phf = {'correct': pronunciation_phf, col_phf : df_phf}
    Cmp_df_Jz = {'correct': pronunciation_Jz, col_Jz : df_Jz}

    dafrm_phf = pd.DataFrame(Cmp_df_phf, columns=['correct', col_phf])
    dafrm_Jz = pd.DataFrame(Cmp_df_Jz, columns=['correct', col_Jz])

    CF_phf = pd.crosstab(dafrm_phf['correct'], dafrm_phf[col_phf], rownames=['spk_pron'], colnames=[df_name])
    CF_Jz = pd.crosstab(dafrm_Jz['correct'], dafrm_Jz[col_Jz], rownames=['spk_pron'], colnames=[df_name])
    
    CR_phf = classification_report(pronunciation_phf, df_phf)
    CR_Jz = classification_report(pronunciation_Jz, df_Jz)
    print(df_name)
    print(CR_phf, '\n', CR_Jz, '\n\n')
    return(CF_phf, CF_Jz)


pfJz_phf, pfJz_Jz = calculate_conf_mat('p.f.J.z', 1)
pfJs_phf, pfJs_Jz = calculate_conf_mat('p.f.J.s', 2)
phsJs_phf, phsJs_Jz = calculate_conf_mat('ph.s.J.s', 3)
phfcs_phf, phfcs_Jz = calculate_conf_mat('ph.f.c.s', 4)
phfJz_phf, phfJz_Jz = calculate_conf_mat('ph.f.J.z', 5)

pfcz_phf, pfcz_Jz = calculate_conf_mat('ph.f.c.z', 6)
psJz_phf, psJz_Jz = calculate_conf_mat('p.s.J.z', 7)
pscs_phf, pscs_Jz = calculate_conf_mat('p.s.c.s', 8)
phscz_phf, phscz_Jz = calculate_conf_mat('ph.s.c.z', 9)
phfJs_phf, phfJs_Jz = calculate_conf_mat('ph.f.J.s', 10)
phsJz_phf, phsJz_Jz = calculate_conf_mat('ph.s.J.z', 11)

print(pfJz_phf, '\n\n')
print(pfJz_Jz, '\n\n')

print(pfJs_phf, '\n\n')
print(pfJs_Jz, '\n\n')

print(phsJs_phf, '\n\n')
print(phsJs_Jz, '\n\n')

print(phfcs_phf, '\n\n')
print(phfcs_Jz, '\n\n')

print(phfJz_phf, '\n\n')
print(phfJz_Jz, '\n\n')

print(pfcz_phf, '\n\n')
print(pfcz_Jz, '\n\n')

print(psJz_phf, '\n\n')
print(psJz_Jz, '\n\n')

print(pscs_phf, '\n\n')
print(pscs_Jz, '\n\n')

print(phscz_phf, '\n\n')
print(phscz_Jz, '\n\n')

print(phfJs_phf, '\n\n')
print(phfJs_Jz, '\n\n')

print(phfJz_phf, '\n\n')
print(phfJz_Jz, '\n\n')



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