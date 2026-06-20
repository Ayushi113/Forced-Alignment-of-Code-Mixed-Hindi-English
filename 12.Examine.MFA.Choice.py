import tgt, os
import pandas as pd
import re

dir_alignments = '/home/ayushi/Projects_2019/codemixed_analysis/variation_GRID/'
source_sents = open('../text_data/36.To.TextGrids.txt').read().splitlines()

source_dic = {item.split('\t')[0]:item.split('\t')[1] for item in source_sents}
#target_phones = ['P', 'J', 'z']
target_phones = ['z']
target_phones_dic = {'P':['pʰ', 'f', 's', 'p'], 'J':['J', 'z', 'c'], 'z':['z', 'J', 's']}

def have_target():
    target_list = []
    for idx, sent in source_dic.items():
        sent = sent.split(' ')
        for wd in sent:
            if any(let in target_phones for let in wd):
               target_list.append([idx, sent, wd])
    return target_list

target_sentences = have_target()

def get_pos(wd):
    new_w = line = re.sub(r"ʰ|1|2|3|4", "", wd)
    posn = []
    for pos, ph in enumerate(new_w):
        if ph in target_phones:
             posn.append(pos)
    return posn

def get_selection(txtgrd,entry, d):
    final_entry = []
    spk_idx = entry[0][0:5]
    tgx = tgt.read_textgrid(txtgrd)
    words_tier = tgx.get_tier_by_name(spk_idx + ' - words')
    phonemes_tier = tgx.get_tier_by_name(spk_idx + ' - phones')
    ct = 0
    for wd in words_tier:
        ct = ct + 1
        if wd.text == entry[2].lower():
           #print (wd.text)    
           pos_ids = get_pos(entry[2])
           #print (pos_ids)
           wd_st, wd_end = wd.start_time, wd.end_time
           ph_win = phonemes_tier.get_annotations_between_timepoints(wd_st, wd_end, left_overlap=True, right_overlap=True)
           for ph in pos_ids:
               final_entry.append('\t'.join([entry[0].strip()+'.TextGrid' + '_' + str(ct) + '_' + entry[2]  + '_' + str(ph+1), ph_win[ph].text, d]))

    return final_entry
variation_full = []
def get_output(dr):
    choices = []
    dr_inp = dir_alignments + '/' + dr + '/'
    for sent in target_sentences:
        tgt_file = sent[0].strip() + '.TextGrid'
        tgt_inp = dr_inp + tgt_file
        if tgt_file in os.listdir(dr_inp):
           #print (tgt_file, sent)    
           fin = get_selection(tgt_inp, sent, dr)
           choices.append(fin)
    return choices
choix = []
row_id = []
for dr in os.listdir(dir_alignments):
    print ("Going into:",dr)
    choices = get_output(dr)
    choiceX = [item for sublist in choices for item in sublist]
    row_id = [ch.split('\t')[0] for ch in choiceX] 
    phoneme = [ch.split('\t')[1] for ch in choiceX]
    choix.append(phoneme)

#row_dict = {'name': row_id, 'ph.s.J.s': choix[0], 'p.s.C.s': choix[1], 'P.f.C.z': choix[2], 'Ph.f.J.z': choix[3]}

#row_dict = {'name': row_id, 'ph.f.c.z': choix[0], 'p.f.J.z': choix[1], 'p.f.J.s': choix[2], 'ph.s.J.s': choix[3], 'ph.f.c.s': choix[4],  'ph.f.J.z': choix[5], 'p.f.c.z': choix[6], 'p.s.J.z': choix[7], 'p.s.c.s': choix[8], 'ph.s.c.z': choix[9], 'ph.f.J.s': choix[10], 'ph.s.J.z': choix[11]}

row_dict = {'name': row_id, 'ph.f.c.z': choix[0], 'p.f.J.z': choix[1], 'ph.f.c.s': choix[2], 'ph.f.J.z': choix[3], 'p.s.J.z': choix[4],  'ph.f.J.s': choix[5], 'ph.s.J.z': choix[6]}

df = pd.DataFrame(row_dict)

with open('/home/ayushi/Projects_2019/codemixed_analysis/Have-X/new/z_all3.txt', 'a') as f:
    f.write(df.to_string(header = True, index = False))

'''
ph.f.c.z
p.f.J.z
ph.f.c.s
ph.f.J.z
p.s.J.z
ph.f.J.s
ph.s.J.z
'''





'''
Ph.s.J.s
P.s.C.s
P.f.C.z
Ph.f.J.z
----
ph.f.c.z
p.f.J.z
p.f.J.s
ph.s.J.s
ph.f.c.s
ph.f.J.z
p.f.c.z
p.s.J.z
p.s.c.s
ph.s.c.z
ph.f.J.s
ph.s.J.z
'''

#1. Go into the directory
#2. Pick textgrid
#3. Open textgrid
#4. look for word
#5. Go into phoneme level for word duration
#    -- check if every phone ka parent in target_phones
#   -- get that phoneme 



