import tgt
import os
golden_dir = '../Evaluation.Dataset/Sample_Gold/'
aligned_by_CodeMixed = '../Evaluation.Dataset/Sample_CodeMixed/'

eng_lex = open('../text_data/45.New.EngWords.Espeak.txt').read().splitlines()
eng_wordList = [eng.split('\t')[0] for eng in eng_lex]

golden_gridFiles = [fil for fil in os.listdir(golden_dir) if fil.endswith('.TextGrid')]
CM_gridFiles = [fil for fil in os.listdir(aligned_by_CodeMixed)]

# Gold, 2a, 2b, 2c
golden_INFO = [] 
cm_INFO = []

for gold, cdm in zip(sorted(golden_gridFiles), sorted(CM_gridFiles)):
    grid_gold = golden_dir + gold
    grid_cdm = aligned_by_CodeMixed + cdm

    gold_grid = tgt.io.read_textgrid(grid_gold)
    cdm_grid = tgt.io.read_textgrid(grid_cdm)  

    spk_id = os.path.splitext(grid)[0][0:5]
    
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

    for gld_wd, cdm_wd in zip(sorted(words_gold), sorted(words_cdm)):
        if gld_wd.text != cdm_wd.text:
           print('Abort')
           exit(0)
        elif gld_wd.text == cdm_wd.text:
             if gld_wd.text in eng_wordList:
                gld_start = gld_wd.start_time
                gld_end = gld_wd.end_time

                cmd_start = cmd_wd.start_time
                cmd_end = cmd_wd.end_time

                gld_word_annotations = phones_gold.get_annotations_between_timepoints(gld_start, gld_end, left_overlap=False, right_overlap=False)
                cmd_word_annotations = phones_cdm.get_annotations_between_timepoints(cmd_start, cmd_end, left_overlap=False, right_overlap=False)

                for idx, cm_phone in enumerate(cmd_word_annotations):
                    if idx == 0:
                       cm_phone_start = gld_wd.start_time
                       cm_phone_end = cm_phone.end_time
                       
                    elif idx == len(cmd_word_annotations)-1:
                         cm_phone_start = cm_wd.start_time
                         cm_phone_end = gld_wd.end_time
                    else:
                        cm_phone_start = cm_phone.start_time
                        cm_phone_end = cm_phone.end_time                      
                      
                    cm_phone_label = cm_phone.text
                    cm_info = [str(round(cm_phone_start, 2)), str(round(cm_phone_end,2)), cm_phone_label, gld_wd.text, cdm_grid]
                   cm_INFO.append(cm_info)
           

             for gld_phone in gld_Word_annotations:
                 gld_phone_start = gld_phone.start_time
                 gld_phone_end = gld_phone.end_time

                 gld_phone_label = phone.text
                 info = [str(round(gld_gld_phone_start,2)), str(round(gld_phone_end,2)), gld_phone_label, gld_wd.text, gold_grid]
                 golden_INFO.append(info)
        else:
            print('Non-English')
            continue

with open('../Evaluation.Dataset/CM_Aligned_Info.txt', 'w') as outFile:
     for lin in cm_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')

with open('../Evaluation.Dataset/Gold_Aligned_Info2.txt', 'w') as outFile:
     for lin in golden_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')
#get_info_table()






           # First get gold vs code-mixed:





    


