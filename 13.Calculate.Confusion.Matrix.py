import pandas as pd
#from pandas_ml import ConfusionMatrix

text_file = open('../variation_MFA/manualcheckfiles/All.Phonemes.10.percent.txt').read().splitlines()
text_file = [tf for tf in text_file if 'zʰ' not in tf]
text_file = [tf.split('\t') for tf in text_file]


target_phones = ['J', 'z', 'pʰ', 'f']
text_file = [tf for tf in text_file if len(tf) == 6 and tf[5] in target_phones]
ph_s_J_s = [tf[1] for tf in text_file]
p_s_c_s	= [tf[2] for tf in text_file]
p_f_c_z	= [tf[3] for tf in text_file]
ph_f_J_z = [tf[4] for tf in text_file]
pronunciation = [tf[5] for tf in text_file]

Cmp_ph_s_J_s = {'correct': pronunciation, 'ph.s.J.s': ph_s_J_s}
Cmp_p_s_c_s	= {'correct': pronunciation, 'p.s.c.s': p_s_c_s}
Cmp_p_f_c_z	= {'correct': pronunciation, 'p.f.c.z': p_f_c_z}
Cmp_ph_f_J_z = {'correct': pronunciation, 'ph.f.J.z': ph_f_J_z}

df_ph_s_J_s = pd.DataFrame(Cmp_ph_s_J_s, columns=['correct','ph.s.J.s'])
df_p_s_c_s = pd.DataFrame(Cmp_p_s_c_s, columns=['correct','p.s.c.s'])
df_p_f_c_z = pd.DataFrame(Cmp_p_f_c_z, columns=['correct','p.f.c.z'])
df_ph_f_J_z = pd.DataFrame(Cmp_ph_f_J_z, columns=['correct','ph.f.J.z'])

#confusion_matrix = pd.crosstab(df['y_Actual'], df['y_Predicted'], rownames=['Actual'], colnames=['Predicted'])

CF_ph_s_J_s = pd.crosstab(df_ph_s_J_s['correct'], df_ph_s_J_s['ph.s.J.s'], rownames=['spk_pron'], colnames=['ph.s.J.s'])
CF_p_s_c_s = pd.crosstab(df_p_s_c_s['correct'], df_p_s_c_s['p.s.c.s'], rownames=['spk_pron'], colnames=['p.s.c.s'])
CF_p_f_c_z = pd.crosstab(df_p_f_c_z['correct'], df_p_f_c_z['p.f.c.z'], rownames=['spk_pron'], colnames=['p.f.c.z'])
CF_ph_f_J_z = pd.crosstab(df_ph_f_J_z['correct'], df_ph_f_J_z['ph.f.J.z'], rownames=['spk_pron'], colnames=['ph.f.J.z'])

'''
CFF_ph_s_J_s = ConfusionMatrix(df_ph_s_J_s['correct'], df_ph_s_J_s['ph.s.J.s'])
CFF_p_s_c_s = ConfusionMatrix(df_p_s_c_s['correct'], df_p_s_c_s['p.s.c.s'])
CFF_p_f_c_z = ConfusionMatrix(df_p_f_c_z['correct'], df_p_f_c_z['p.f.c.z'])
CFF_ph_f_J_z = ConfusionMatrix(df_ph_f_J_z['correct'], df_ph_f_J_z['ph.f.J.z'])
'''


print(CF_ph_s_J_s, '\n')
#CFF_ph_s_J_s.print_stats()
print(CF_p_s_c_s, '\n')
print(CF_p_f_c_z, '\n')
print(CF_ph_f_J_z, '\n')

