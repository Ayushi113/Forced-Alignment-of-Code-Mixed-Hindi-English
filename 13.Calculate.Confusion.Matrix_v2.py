import pandas as pd
#from pandas_ml import ConfusionMatrix

text_file = open('../variation_MFA/manualcheckfiles/Picked.Lines.Manual.txt').read().splitlines()
text_file = [tf for tf in text_file if 'zʰ' not in tf]
text_file = [tf.split('\t') for tf in text_file]


ph_f = ['pʰ', 'f']
J_z = ['J', 'z']
list_ph_f = [tf for tf in text_file if len(tf) == 6 and tf[5] in ph_f]
list_J_z = [tf for tf in text_file if len(tf) == 6 and tf[5] in J_z]

phsJs_phf = [tf[1] for tf in list_ph_f]
phsJs_Jz = [tf[1] for tf in list_J_z]

pscs_phf = [tf[2] for tf in list_ph_f]
pscs_Jz	= [tf[2] for tf in list_J_z]

pfcz_phf = [tf[3] for tf in list_ph_f]
pfcz_Jz	= [tf[3] for tf in list_J_z]


phfJz_phf = [tf[4] for tf in list_ph_f]
phfJz_Jz = [tf[4] for tf in list_J_z]

pronunciation_phf = [tf[5] for tf in list_ph_f]
pronunciation_Jz = [tf[5] for tf in list_J_z]

Cmp_phsJs_phf = {'correct': pronunciation_phf, 'phsJs_phf': phsJs_phf}
Cmp_phsJs_Jz = {'correct': pronunciation_Jz, 'phsJs_Jz': phsJs_Jz}

Cmp_pscs_phf = {'correct': pronunciation_phf, 'pscs_phf': pscs_phf}
Cmp_pscs_Jz = {'correct': pronunciation_Jz, 'pscs_Jz': pscs_Jz}

Cmp_pfcz_phf = {'correct': pronunciation_phf, 'pfcz_phf': pfcz_phf}
Cmp_pfcz_Jz = {'correct': pronunciation_Jz, 'pfcz_Jz': pfcz_Jz}

Cmp_phfJz_phf = {'correct': pronunciation_phf, 'phfJz_phf': phfJz_phf}
Cmp_phfJz_Jz = {'correct': pronunciation_Jz, 'phfJz_Jz': phfJz_Jz}



df_phsJs_phf = pd.DataFrame(Cmp_phsJs_phf, columns=['correct','phsJs_phf'])
df_phsJs_Jz = pd.DataFrame(Cmp_phsJs_Jz, columns=['correct','phsJs_Jz'])

df_pscs_phf = pd.DataFrame(Cmp_pscs_phf, columns=['correct','pscs_phf'])
df_pscs_Jz = pd.DataFrame(Cmp_pscs_Jz, columns=['correct','pscs_Jz'])

df_pfcz_phf = pd.DataFrame(Cmp_pfcz_phf, columns=['correct','pfcz_phf'])
df_pfcz_Jz = pd.DataFrame(Cmp_pfcz_Jz, columns=['correct','pfcz_Jz'])

df_phfJz_phf = pd.DataFrame(Cmp_phfJz_phf, columns=['correct','phfJz_phf'])
df_phfJz_Jz = pd.DataFrame(Cmp_phfJz_Jz, columns=['correct','phfJz_Jz'])


#confusion_matrix = pd.crosstab(df['y_Actual'], df['y_Predicted'], rownames=['Actual'], colnames=['Predicted'])

CF_phsJs_phf = pd.crosstab(df_phsJs_phf['correct'], df_phsJs_phf['phsJs_phf'], rownames=['spk_pron'], colnames=['ph.s.J.s'])
CF_phsJs_Jz = pd.crosstab(df_phsJs_Jz['correct'], df_phsJs_Jz['phsJs_Jz'], rownames=['spk_pron'], colnames=['p.s.c.s'])

CF_pscs_phf = pd.crosstab(df_pfcz_phf['correct'], df_pscs_phf['pscs_phf'], rownames=['spk_pron'], colnames=['p.f.c.z'])
CF_pscs_Jz = pd.crosstab(df_pfcz_Jz['correct'], df_pscs_Jz['pscs_Jz'], rownames=['spk_pron'], colnames=['p.f.c.z'])


CF_pfcz_phf = pd.crosstab(df_pfcz_phf['correct'], df_pfcz_phf['pfcz_phf'], rownames=['spk_pron'], colnames=['p.f.c.z'])
CF_pfcz_Jz = pd.crosstab(df_pfcz_Jz['correct'], df_pfcz_Jz['pfcz_Jz'], rownames=['spk_pron'], colnames=['p.f.c.z'])


CF_phfJz_phf = pd.crosstab(df_phfJz_phf['correct'], df_phfJz_phf['phfJz_phf'], rownames=['spk_pron'], colnames=['ph.f.J.z'])
CF_phfJz_Jz = pd.crosstab(df_phfJz_Jz['correct'], df_phfJz_Jz['phfJz_Jz'], rownames=['spk_pron'], colnames=['ph.f.J.z'])

'''
CFF_ph_s_J_s = ConfusionMatrix(df_ph_s_J_s['correct'], df_ph_s_J_s['ph.s.J.s'])
CFF_p_s_c_s = ConfusionMatrix(df_p_s_c_s['correct'], df_p_s_c_s['p.s.c.s'])
CFF_p_f_c_z = ConfusionMatrix(df_p_f_c_z['correct'], df_p_f_c_z['p.f.c.z'])
CFF_ph_f_J_z = ConfusionMatrix(df_ph_f_J_z['correct'], df_ph_f_J_z['ph.f.J.z'])
'''
print(CF_phsJs_phf, '\n')
print(CF_phsJs_Jz, '\n\n')

print(CF_pscs_phf, '\n')
print(CF_pscs_Jz, '\n\n')

print(CF_pfcz_phf, '\n')
print(CF_pfcz_Jz, '\n\n')

print(CF_phfJz_phf, '\n')
print(CF_phfJz_Jz, '\n\n')

'''

print(CF_ph_s_J_s, '\n')
#CFF_ph_s_J_s.print_stats()
print(CF_p_s_c_s, '\n')
print(CF_p_f_c_z, '\n')
print(CF_ph_f_J_z, '\n')

'''
