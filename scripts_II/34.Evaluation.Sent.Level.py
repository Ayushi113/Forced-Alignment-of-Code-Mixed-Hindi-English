import tgt
import os

'''
Change thrice: 
CoM-S	CoM-W	HIN-P	HIN-W	ENG-W
Change once (if app):
IsEmbedded = ''
'''


golden_dir = '../Evaluation.June/Pamir_Gold_Standard/'
aligned_by_MFA = '../Evaluation.June/HIN-W_embed/'
IsEmbedded = True

lexicon = open('../text_data_II/44.Complete.Lexicon.Final.txt').read().splitlines()
lex_dict = {wd.split('\t')[0].lower():wd.split('\t')[1] for wd in lexicon}

#aligned_by_MonoHin = '../Evaluation.Dataset/From_HinMono/'

eng_lex = open('../text_data/45.New.EngWords.Espeak.Rerun.txt').read().splitlines()
eng_wordList = [eng.split('\t')[0].lower() for eng in eng_lex]
Ambiguous = open('../text_data/46.New.Part.H.Part.E.Espeak.txt').read().splitlines()
Ambig_Words = [wd.split('\t')[0].lower() for wd in Ambiguous]
eng_wordList = [eng for eng in eng_wordList if eng not in Ambig_Words]


golden_gridFiles = [fil for fil in os.listdir(golden_dir) if fil.endswith('.TextGrid')]
Eng_gridFiles = [fil for fil in os.listdir(aligned_by_MFA)]
#Hin_gridFiles = [fil for fil in os.listdir(aligned_by_MonoHin)]

# Gold, 2a, 2b, 2c
golden_INFO = [] 
eng_INFO = []
hin_INFO = []

def get_prev_fol_phone(IsEmbedded, idx_w, idx_p, word_tier, phone_tier):
    previous_phone, following_phone = '', ''
    print("I am here!!")
    print(phone_tier)
    if IsEmbedded == True:       
       if idx_p == 0:
          if len(phone_tier) > 1:
             if idx_w == 0:
                previous_phone_within = '#'
                previous_phone_across = '#'
                following_phone_within = phone_tier[idx_p+1].text
                following_phone_across = phone_tier[idx_p+1].text
             else:
                previous_phone_across = lex_dict[word_tier[idx_w-1].text].split(' ')[-1]
                previous_phone_within = '#'
                following_phone_within = phone_tier[idx_p+1].text
                following_phone_across = phone_tier[idx_p+1].text
          elif len(phone_tier) == 1:
             previous_phone_within = '#'
             previous_phone_across = lex_dict[word_tier[idx_w-1].text].split(' ')[-1]
             following_phone_within = '#'
             following_phone_across = lex_dict[word_tier[idx_w+1].text].split(' ')[0]
       elif idx_p == len(phone_tier)-1:
            print("I should be here!")
            if idx_w == len(word_tier)-1:
               print("I should be here!!")
               previous_phone_within = phone_tier[idx_p-1].text
               previous_phone_across = phone_tier[idx_p-1].text
               following_phone_within = '#'
               following_phone_across = '#'
            else:
               previous_phone_within = phone_tier[idx_p-1].text
               previous_phone_across = phone_tier[idx_p-1].text
               following_phone_within = '#'
               following_phone_across = lex_dict[word_tier[idx_w+1].text].split(' ')[0]

       else:
            previous_phone_within = phone_tier[idx_p-1].text
            previous_phone_across = phone_tier[idx_p-1].text
            following_phone_within = phone_tier[idx_p+1].text
            following_phone_across = phone_tier[idx_p+1].text

    elif IsEmbedded == False:
         if idx_p == 0:
            previous_phone_within = '#'
            previous_phone_across = '#'
            if len(phone_tier) > 1:
               following_phone_within = phone_tier[idx_p+1].text
               following_phone_across = phone_tier[idx_p+1].text
            elif len(phone_tier) == 1:
                 following_phone_within = '#'
                 following_phone_across = '#'
         elif idx_p == len(phone_tier)-1:
              previous_phone_within = phone_tier[idx_p-1].text
              previous_phone_across = phone_tier[idx_p-1].text
              following_phone_within = '#'
              following_phone_across = '#'
         else:   
             previous_phone_within = phone_tier[idx_p-1].text
             previous_phone_across = phone_tier[idx_p-1].text
             following_phone_within = phone_tier[idx_p+1].text
             following_phone_across = phone_tier[idx_p+1].text
    return(previous_phone_within, following_phone_within, previous_phone_across, following_phone_across)

for grid in golden_gridFiles:
    print(grid)
    grid_file = golden_dir + grid

    text_grid = tgt.io.read_textgrid(grid_file, encoding="utf-16")    
    spk_id = os.path.splitext(grid)[0][0:5]
    
    words_tier = text_grid.get_tier_by_name(spk_id + ' - words')
    words_tier = [wd for wd in words_tier if wd.text != 'sp']
    words_tier = [wd for wd in words_tier if wd.text != 'sil']

    grid_basename = grid.replace('.TextGrid', '')    
    print("\n\nyour sent:", [wd.text for wd in words_tier])
    To_Eval = [fil for fil in Eng_gridFiles if grid_basename in fil]
    
    phones_tier = text_grid.get_tier_by_name(spk_id + ' - phones')
    for idx, wd in enumerate(words_tier):
        if wd.text in eng_wordList:
           word_start = wd.start_time
           word_end = wd.end_time
           aligned_word = To_Eval
           print(aligned_word)
           if len(aligned_word) == 0:
              continue
           elif len(aligned_word) > 1:
                print("Can't handle repetitions..")
                exit(0)
           else:
               #print("English..", wd.text, grid)
               aligned_file = aligned_word[0]
               text_grid = tgt.io.read_textgrid(aligned_by_MFA + aligned_file)                       
               aligned_words_tier = text_grid.get_tier_by_name(spk_id + ' - words')
               aligned_words_tier = [wd for wd in aligned_words_tier if wd.text != 'sp']
               aligned_words_tier = [wd for wd in aligned_words_tier if wd.text != 'sil']

               gold_word = words_tier[idx]
               gold_word_start = gold_word.start_time
               gold_word_end = gold_word.end_time

               tword = aligned_words_tier[idx]
               tword_start = tword.start_time
               tword_end = tword.end_time


               al_phones_tier = text_grid.get_tier_by_name(spk_id + ' - phones')
               aligned_phones_tier = al_phones_tier.get_annotations_between_timepoints(tword_start, tword_end, left_overlap=False, right_overlap=False)
               aligned_phones_tier = [ph for ph in aligned_phones_tier if ph.text != 'sp']
               aligned_phones_tier = [ph for ph in aligned_phones_tier if ph.text != 'sil']

               for idxp, phone in enumerate(aligned_phones_tier):
                   al_phone_label = phone.text
                   if idxp == 0:
                       al_phone_start = gold_word.start_time
                       al_phone_end = phone.end_time
                   elif idxp == len(aligned_phones_tier)-1:
                        al_phone_start = phone.start_time
                        al_phone_end = gold_word.end_time
                   else:
                        al_phone_start = phone.start_time
                        al_phone_end = phone.end_time
                   print('\nFor aligned:')
                   print(wd.text, grid)
                   prev_phone_within, fol_phone_within, prev_phone_across, fol_phone_across = get_prev_fol_phone(IsEmbedded, idx, idxp, words_tier, aligned_phones_tier)
                   print(prev_phone_within, fol_phone_within, phone)
                   al_info = [str(round(al_phone_start, 2)), str(round(al_phone_end,2)), al_phone_label.lower(), prev_phone_within.lower(), fol_phone_within.lower(), prev_phone_across.lower(), fol_phone_across.lower(), wd.text, str(idx), grid]
                   

                   eng_INFO.append(al_info)                 
                               

           inWord_annotations = phones_tier.get_annotations_between_timepoints(word_start, word_end, left_overlap=False, right_overlap=False)
           inWord_annotations = [ph for ph in inWord_annotations if ph.text != 'sp']
           inWord_annotations = [ph for ph in inWord_annotations if ph.text != 'sil']
           print(inWord_annotations)


           for idx_ph, phone in enumerate(inWord_annotations):
               print('\nFor gold:')
               prev_phone_within, fol_phone_within, prev_phone_across, fol_phone_across = get_prev_fol_phone(IsEmbedded, idx, idx_ph, words_tier, inWord_annotations)
               print(prev_phone_within, fol_phone_within, phone)
               phone_start = phone.start_time
               phone_end = phone.end_time

               phone_label = phone.text
               info = [str(round(phone_start, 2)), str(round(phone_end,2)), phone_label.lower(), prev_phone_within.lower(), fol_phone_within.lower(), prev_phone_across.lower(), fol_phone_across.lower(), wd.text, str(idx), grid]
               golden_INFO.append(info)
        else:
            #print('Non-English')
            continue

title = ['LeftB', 'RightB', 'Phone', 'PrevPhWithin', 'NextPhWithin', 'PrevPhAcross', 'NextPhAcross', 'Word', 'Index', 'TextGrid']

with open('../text_data_II/Info_Files/Embedded_HIN-W_Info.txt', 'w') as outFile:
#with open('../text_data_II/Info_Files/Aligned_ENG-W_Info.txt', 'w') as outFile:
     outFile.write('\t'.join(title))
     outFile.write('\n')
     for lin in eng_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')

with open('../text_data_II/Info_Files/Gold-w-HIN-W_Embedded_Info.txt', 'w') as outFile:
#with open('../text_data_II/Info_Files/Gold-w-ENG-W_Aligned_Info.txt', 'w') as outFile:
     outFile.write('\t'.join(title))
     outFile.write('\n')
     for lin in golden_INFO:
         outFile.write('\t'.join(lin))
         outFile.write('\n')
#get_info_table()






           # First get gold vs code-mixed:


'''
                   if idxp != len(aligned_phones_tier)-1:
                      al_phone_start = phone.start_time + word_start
                      al_phone_end = phone.end_time + word_start

                      
                   elif idxp == len(aligned_phones_tier)-1:
                        al_phone_start = phone.start_time + word_start
                        al_phone_end = word_end
'''
  


    


