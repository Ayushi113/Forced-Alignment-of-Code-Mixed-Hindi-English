import tgt
import os
golden_dir = '../Evaluation.Dataset/Sample_Gold/'
aligned_by_CodeMixed = '../Evaluation.Dataset/Sample_CodeMixed/'
aligned_by_MonoEng = '../Evaluation.Dataset/Sample_EngMono/'
aligned_by_MonoHin = '../Evaluation.Dataset/Sample_HinMono/'

eng_lex = open('../text_data/45.New.EngWords.Espeak.txt').read().splitlines()
eng_wordList = [eng.split('\t')[0] for eng in eng_lex]

golden_gridFiles = [fil for fil in os.listdir(golden_dir) if fil.endswith('.TextGrid')]
Eng_gridFiles = [fil for fil in os.listdir(aligned_by_MonoEng)]
Hin_gridFiles = [fil for fil in os.listdir(aligned_by_MonoHin)]
CM_gridFiles = [fil for fil in os.listdir(aligned_by_CodeMixed)]

# Gold, 2a, 2b, 2c
golden_INFO = [] 
eng_INFO = []

for grid in golden_gridFiles:
    grid_file = golden_dir + grid

    text_grid = tgt.io.read_textgrid(grid_file)    
    spk_id = os.path.splitext(grid)[0][0:5]
    
    words_tier = text_grid.get_tier_by_name(spk_id + ' - words')
    grid_basename = grid.replace('.TextGrid', '')    

    To_Eval = [fil for fil in Eng_gridFiles if grid_basename in fil]    
    phones_tier = text_grid.get_tier_by_name(spk_id + ' - phones')
    for idx, wd in enumerate(words_tier):
        print('\n\n')
        if wd.text in eng_wordList:
           word_start = wd.start_time
           word_end = wd.end_time

           aligned_word = [fil for fil in To_Eval if '_'+wd.text+'_' in fil]
           if len(aligned_word) == 0:
              continue
           elif len(aligned_word) > 1:
                print("Can't handle repetitions..")
                exit(0)
           else:
               aligned_file = aligned_word[0]
               text_grid = tgt.io.read_textgrid(aligned_by_MonoEng + aligned_file)                       
               aligned_words_tier = text_grid.get_tier_by_name(spk_id + ' - words')
                   
               aligned_phones_tier = text_grid.get_tier_by_name(spk_id + ' - phones')
               aligned_phones_tier = [ph for ph in aligned_phones_tier if ph.text != 'sp']
               aligned_phones_tier = [ph for ph in aligned_phones_tier if ph.text != 'sil']

               for idx, phone in enumerate(aligned_phones_tier):
                   if idx != len(aligned_phones_tier)-1:
                      al_phone_start = phone.start_time + word_start
                      al_phone_end = phone.end_time + word_start

                      
                   elif idx == len(aligned_phones_tier)-1:
                        al_phone_start = phone.start_time + word_start
                        al_phone_end = word_end

                   al_phone_label = phone.text
                   al_info = [str(round(al_phone_start, 2)), str(round(al_phone_end,2)), al_phone_label, wd.text, grid]
                   eng_INFO.append(al_info)                 
                               

           inWord_annotations = phones_tier.get_annotations_between_timepoints(word_start, word_end, left_overlap=False, right_overlap=False)
           inWord_annotations = [ph for ph in inWord_annotations if ph.text != 'sp']
           inWord_annotations = [ph for ph in inWord_annotations if ph.text != 'sil']


           for phone in inWord_annotations:
               phone_start = phone.start_time
               phone_end = phone.end_time

               phone_label = phone.text
               info = [str(round(phone_start,2)), str(round(phone_end,2)), phone_label, wd.text, grid]
               golden_INFO.append(info)
        else:
            print('Non-English')
            continue

with open('../Evaluation.Dataset/Eng_Aligned_Info.txt', 'w') as outFile:
     for lin in eng_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')

with open('../Evaluation.Dataset/Gold_Aligned_Info.txt', 'w') as outFile:
     for lin in golden_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')
#get_info_table()






           # First get gold vs code-mixed:





    


