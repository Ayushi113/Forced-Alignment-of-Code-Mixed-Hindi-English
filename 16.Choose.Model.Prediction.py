import tgt
import librosa
import os, sys

data_dir = '../variation_GRID/ph.f.c.s/'
output_dir = '../variation_GRID/output_ph.f.c.s/'
source_dir = '../audio_files/audio_files_for_variation/textgrids/'

lexicon = open('../text_data/38.Variant-free.txt').read().splitlines()

grid_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.TextGrid')]
wav_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.wav')]
lex_dict = {lex.split('\t')[0]:lex.split('\t')[1] for lex in lexicon}
J_words = {lex.split('\t')[0]:lex.split('\t')[1] for lex in lexicon if 'J' in lex.split('\t')[0]}
to_debug = []
    
J_orths = [k[:-2].lower() for k in J_words.keys()]
##print(J_orths)
#exit(0)
Sents_Corrections = []
for tgFile, wvFile in zip(sorted(grid_files), sorted(wav_files)):
    '''
    if tgFile.replace('.TextGrid', '') != wvFile.replace('.wav', ''):
       print(tgFile, wvFile)
    else:
        continue
    '''
    grid_file = data_dir + tgFile
    source_grid = source_dir + tgFile

    sound_file = data_dir + wvFile
    spk_id = os.path.splitext(tgFile)[0][0:5]

    out_grid = tgt.TextGrid()
    sent_duration = librosa.get_duration(filename=sound_file)
        
    sent_tier = tgt.IntervalTier(0.0, sent_duration, 'sentence')
    
    source_grid = tgt.io.read_textgrid(source_grid)
    grid = tgt.io.read_textgrid(grid_file)
    
    source_sent = source_grid.get_tier_by_name('sentence')
    for sent in source_sent:
         source_text = sent.text
    words = grid.get_tier_by_name(spk_id + ' - words')
    phones = grid.get_tier_by_name(spk_id + ' - phones')
    ##print('Hi')
    ##print([wd.text for wd in words])
    for i, interval in enumerate(words):

        ##print(i, interval.text, interval.start_time, interval.end_time)
        if interval.text in J_orths:
           potential = {}
           for key, val in J_words.items():
               if interval.text in key.lower():
                  potential[val.replace('J', 'c').replace('z', 's')] = key
                  
           ##print(potential, interval.text, potential.keys())

           start = interval.start_time
           end = interval.end_time
           phone_seq = phones.get_annotations_between_timepoints(start, end, left_overlap=False, right_overlap=False)
           ##print(phone_seq)
           phone_seq = ' '.join([ph.text for ph in phone_seq])
           ##print(phone_seq, '--phseq')
           phone_seq = phone_seq.replace('pʰ', 'f')

           if phone_seq in potential.keys():
              ##print(phone_seq, potential[phone_seq])
              ##print(words)
              words[i].text = potential[phone_seq]
          
    sent_text = [wd.text for wd in words]
    ##print(sent_text)
    source_text = source_text.split(' ')
    source_text = [wd for wd in source_text if wd != '']
    
    for idx, (wd_t, wd_s) in enumerate(zip(sent_text, source_text)):
         sent_text[idx] = sent_text[idx].replace('jʰ', 'Jʰ').replace('j2', 'J2')

         if 'P' in wd_s and 'J' in wd_s:
            sent_text[idx] = wd_s + wd_t[-2:]
            sent_text[idx] = sent_text[idx].replace('ɔ2ɹ', 'ɔɾ')
            sent_text[idx] = sent_text[idx].replace('P', 'f')
            to_debug.append([sent_text[idx], sent_text, tgFile])
         elif 'P' in wd_s and 'J' not in wd_s:
              print(wd_t, wd_s)
              sent_text[idx] = wd_s
              sent_text[idx] = sent_text[idx].replace('ɔ2ɹ', 'ɔɾ')
              sent_text[idx] = sent_text[idx].replace('P', 'f')
              to_debug.append([sent_text[idx], sent_text, source_text, tgFile])
         else:
              to_debug.append([sent_text[idx], sent_text, source_text, tgFile])

    
    sent_text = ' '.join(sent_text)
    Sents_Corrections.append([tgFile.replace('.TextGrid', '').replace('../text_data/', ''), sent_text])

    print(sent_duration)
    sent_tier.add_annotation(tgt.Interval(0.0, sent_duration, sent_text))
    tgtName = output_dir + tgFile.replace('.TextGrid', '.TextGrid')
    out_grid.add_tier(sent_tier)
    tgt.io.write_to_file(out_grid, tgtName, format='long', encoding='utf-8')


with open('../text_data/40.To.TextGrids.Var-free.txt', 'w') as outFile:
     for sent in Sents_Corrections:
         outFile.write('\t'.join(sent))
         outFile.write('\n')
'''
problem = [wd for wd in to_debug if wd[0] not in lex_dict.keys()]
print(problem)
'''
