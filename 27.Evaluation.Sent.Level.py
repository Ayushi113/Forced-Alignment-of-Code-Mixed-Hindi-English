import tgt
import os
golden_dir = '../Evaluation.June/Pamir_Gold_Standard/'
aligned_by_CodeMixed = '../Evaluation.June/CoM-S_embed/'

eng_lex = open('../text_data/45.New.EngWords.Espeak.Rerun.txt').read().splitlines()
Ambiguous = open('../text_data/46.New.Part.H.Part.E.Espeak.txt').read().splitlines()
Ambig_Words = [wd.split('\t')[0] for wd in Ambiguous]
eng_wordList = [eng.split('\t')[0] for eng in eng_lex]
eng_wordList = [eng.lower() for eng in eng_wordList if eng not in Ambig_Words]

golden_gridFiles = [fil for fil in os.listdir(golden_dir) if fil.endswith('.TextGrid')]
CM_gridFiles = [fil for fil in os.listdir(aligned_by_CodeMixed)]
golden_gridFiles = [fil for fil in golden_gridFiles if fil in CM_gridFiles]
IsEmbedded = True

# Gold, 2a, 2b, 2c
golden_INFO = [] 
cm_INFO = []

for gold, cdm in zip(sorted(golden_gridFiles), sorted(CM_gridFiles)):
    grid_gold = golden_dir + gold
    grid_cdm = aligned_by_CodeMixed + gold
    print(grid_gold, grid_cdm)
    gold_grid = tgt.io.read_textgrid(grid_gold, encoding='utf-16')
    cdm_grid = tgt.io.read_textgrid(grid_cdm)  

    spk_id = os.path.splitext(gold)[0][0:5]

    words_gold = gold_grid.get_tier_by_name(spk_id + ' - words')
    words_gold = [wd for wd in words_gold if wd.text != 'sp']
    words_gold = [wd for wd in words_gold if wd.text != 'sil']

    words_cdm = cdm_grid.get_tier_by_name(spk_id + ' - words')
    words_cdm = [wd for wd in words_cdm if wd.text != 'sp']
    words_cdm = [wd for wd in words_cdm if wd.text != 'sil']
    
    phones_gold = gold_grid.get_tier_by_name(spk_id + ' - phones')
    #phones_gold = [wd for wd in phones_gold if wd.text != 'sp']
    #phones_gold = [wd for wd in phones_gold if wd.text != 'sil']

    phones_cdm = cdm_grid.get_tier_by_name(spk_id + ' - phones')
    #phones_cdm = [wd for wd in phones_cdm if wd.text != 'sp']
    #phones_cdm = [wd for wd in phones_cdm if wd.text != 'sil']

    for gld_wd, cdm_wd in zip(words_gold, words_cdm):
        print(gld_wd.text, cdm_wd.text)
        if gld_wd.text != cdm_wd.text:
           print('Abort')
           exit(0)
        elif gld_wd.text == cdm_wd.text:
             if gld_wd.text in eng_wordList:
                gld_start = gld_wd.start_time
                gld_end = gld_wd.end_time

                cmd_start = cdm_wd.start_time
                cmd_end = cdm_wd.end_time

                gld_word_annotations = phones_gold.get_annotations_between_timepoints(gld_start, gld_end, left_overlap=False, right_overlap=False)
                cmd_word_annotations = phones_cdm.get_annotations_between_timepoints(cmd_start, cmd_end, left_overlap=False, right_overlap=False)

                for idx, cm_phone in enumerate(cmd_word_annotations):
                    if idx == 0:
                       cm_phone_start = gld_wd.start_time
                       cm_phone_end = cm_phone.end_time
                       
                    elif idx == len(cmd_word_annotations)-1:
                         cm_phone_start = cm_phone.start_time
                         cm_phone_end = gld_wd.end_time
                    else:
                        cm_phone_start = cm_phone.start_time
                        cm_phone_end = cm_phone.end_time                      
                      
                    cm_phone_label = cm_phone.text
                    cm_info = [str(round(cm_phone_start, 2)), str(round(cm_phone_end,2)), cm_phone_label, cdm_wd.text, gold]
                    cm_INFO.append(cm_info)
           

                for gld_phone in gld_word_annotations:
                    gld_phone_start = gld_phone.start_time
                    gld_phone_end = gld_phone.end_time

                    gld_phone_label = gld_phone.text
                    info = [str(round(gld_phone_start,2)), str(round(gld_phone_end,2)), gld_phone_label, gld_wd.text, gold]
                    golden_INFO.append(info)
        else:
            print('Non-English')
            continue
title = 'Left\tRight\tPhone\tWord\tTextGrid'
with open('../text_data_II/Info_Files/Embedded_CoM-S_Info.txt', 'w') as outFile:
     outFile.write(title)
     outFile.write('\n')
     for lin in cm_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')

with open('../text_data_II/Info_Files/Gold-w-CoM-S_Embedded_Info.txt', 'w') as outFile:
     outFile.write(title)
     outFile.write('\n')
     for lin in golden_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')
#get_info_table()






           # First get gold vs code-mixed:





    


