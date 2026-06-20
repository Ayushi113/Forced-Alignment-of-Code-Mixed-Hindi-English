import tgt  # textgrid tools, 
import sox  # https://pysox.readthedocs.io/en/latest/api.html
import numpy as np
import glob, re, sys, os


# note: change paths for your machine
data_dir = '../For.Pamir.Exp.I/outp_exp_1_from_pamir_v3/'
engwords = open('../text_data/45.New.EngWords.Espeak.Rerun.txt').read().splitlines()
output_dir = '../For.Pamir.Exp.I/output_chunks_rerun/'


EngWords = [eng.split('\t')[0] for eng in engwords]
EngWords = [eng.lower() for eng in EngWords]


grid_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.TextGrid')]
snd_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.wav')]
snd = [fil.replace('.wav', '') for fil in snd_files]
grd = [fil.replace('.TextGrid', '') for fil in grid_files]
if len(snd) == len(grd):
   print('All good! :)')
else:
   print('Extra wav files:', [f for f in snd if f not in grd])
   print('Extra grid files:', [f for f in grd if f not in snd])
   sys.exit(0)
timestamp_information = []
for grid_file in grid_files:
    #print('Collecting stats for:\n')
    #print(grid_file)
    spk_id = os.path.splitext(grid_file)[0][0:5]
    grid_file = data_dir + grid_file


    grid = tgt.io.read_textgrid(grid_file)
    words = grid.get_tier_by_name(spk_id + ' - words')

    timestamp_parts = []
    labfile_text = []
    part_start, part_end = 0.0, 0.0
 
    for i, interval in enumerate(words):
        #print(interval.text)


        if i == 0 and interval.text in EngWords:
           part_start = interval.start_time
           if words[1].text not in EngWords:
              part_end = interval.end_time
              words_annotations = words.get_annotations_between_timepoints(part_start, part_end, left_overlap=False, right_overlap=False) 
              labfile_text.append(words_annotations)
              #print(labfile_text)
              #exit(0)

              timestamp_parts.append([part_start, part_end, i])
              part_start = interval.end_time
           elif words[1].text in EngWords:
                print("I'm here")
                part_end = interval.end_time
                words_annotations = words.get_annotations_between_timepoints(part_start, part_end, left_overlap=False, right_overlap=False) 
                labfile_text.append(words_annotations)
                #print(labfile_text)
              #exit(0)

                timestamp_parts.append([part_start, part_end, i])
                part_start = interval.end_time # new part started
                part_end = words[i+1].end_time

                words_annotations = words.get_annotations_between_timepoints(part_start, part_end, left_overlap=False, right_overlap=False)                                 
                #print(words_annotations, part_start, part_end)
                labfile_text.append(words_annotations)
                #print(labfile_text)

                timestamp_parts.append([part_start, part_end, i+1])
                #print(timestamp_parts)
                part_start = part_end

        elif i == len(words)-1:
           part_end = interval.end_time
           words_annotations = words.get_annotations_between_timepoints(part_start, part_end, left_overlap=False, right_overlap=False) 
           labfile_text.append(words_annotations)
           ##print(labfile_text)

           timestamp_parts.append([part_start, part_end, i])
        else:
            start_time = interval.start_time
            if words[i+1].text not in EngWords:
               part_end = interval.end_time
            elif words[i+1].text in EngWords and i != len(words)-1:
                 #print('Inside next word condition..', interval.text, words[i+1].text)
                 part_end = interval.end_time
                 words_annotations = words.get_annotations_between_timepoints(part_start, part_end, left_overlap=False, right_overlap=False)                                 
                 #print(words_annotations, part_start, part_end)
                 labfile_text.append(words_annotations)
                 #print(labfile_text)
                 timestamp_parts.append([part_start, part_end, i+1])


                 part_start = interval.end_time # new part started             
                 part_end = words[i+1].end_time 
                 
                 words_annotations = words.get_annotations_between_timepoints(part_start, part_end, left_overlap=False, right_overlap=False)                                 
                 #print(words_annotations, part_start, part_end)
                 labfile_text.append(words_annotations)
                 #print(labfile_text)

                 timestamp_parts.append([part_start, part_end, i+1])
                 #print(timestamp_parts)
                 part_start = part_end

    
    labfile_chunks = []
    for chunk in labfile_text:
        ch = []
        for intvl in chunk:
            word = intvl.text
            ch.append(word)
        labfile_chunks.append(ch)

    labfile_chunks = [lc for lc in labfile_chunks if len(lc) != 0]
   
    #print(labfile_chunks)
    timestamp_parts = [tim for tim in timestamp_parts if tim[0] != tim[1]]
    #print(timestamp_parts)

    
    for num, (tim, tex) in enumerate(zip(timestamp_parts, labfile_chunks)):
        tag = ''
        #print('Writing output..')
        snd_file_in = grid_file
        snd_file_in = re.sub('.TextGrid', '.wav', snd_file_in)
        if any(t in EngWords for t in tex):
           tag = 'IDX'+str(tim[2]) + '_' + tex[0] +  '_ENG'
           filename = os.path.basename(snd_file_in).replace('.wav', '') + '_' + tag + '.wav'
           #print(tex, tag)
                  
        else:
             tag = 'HIN'
             filename = os.path.basename(snd_file_in).replace('.wav', '') + "_part_" + str(num+1) + '_' + tag + '.wav'
        ##print(tex, tag)
        #exit(0)
        
       
        grid_out = tgt.TextGrid()
        durn = tim[1] - tim[0]
        durn = round(durn, 2)
        sent_out = tgt.IntervalTier(0.0, durn, 'sentence')
        
        
        snd_file_out = output_dir + filename
        info = [os.path.basename(grid_file), "_part_" + str(num+1), str(tim[0]), str(tim[1]), ' '.join(tex), tag]
        timestamp_information.append(info)
        if tim[0] == tim[1]:
           continue
        else:
           tfm = sox.Transformer()
           tfm.trim(tim[0], tim[1])
           tfm.rate(16000) 
           tfm.build(snd_file_in, snd_file_out)

           grid_out.add_tier(sent_out)
           sent_out.add_annotation(tgt.Interval(0.0, durn, ' '.join(tex)))
        
           snd_file_out = os.path.basename(snd_file_out)
           grid_file_out = re.sub('.wav', '.TextGrid', snd_file_out)
           tgt.io.write_to_file(grid_out, output_dir + grid_file_out, format='long')
      
with open('../For.Pamir.Exp.I/Sample.Timestamps.txt', 'w') as outFile:
     for lin in timestamp_information:
         outFile.write('\t'.join(lin))
         outFile.write('\n')
