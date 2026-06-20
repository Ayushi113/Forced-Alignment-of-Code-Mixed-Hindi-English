import tgt  # textgrid tools, https://textgridtools.readthedocs.io/en/stable/api.html
import sox  # https://pysox.readthedocs.io/en/latest/api.html
import numpy as np
import glob, re, sys, os


# note: change paths for your machine
data_dir = '../For.Pamir.Exp.I/outp_exp_1_from_pamir_v3/'
output_dir = '../For.Pamir.Exp.I/word_level_chunks/'
#data_dir = '../For.Pamir.Exp.I/sample/'
#output_dir = '../For.Pamir.Exp.I/sample_chunks/'

engwords = open('../text_data/45.New.EngWords.Espeak.Rerun.txt').read().splitlines()
EngWords = [eng.split('\t')[0] for eng in engwords]
EngWords = [eng.lower() for eng in EngWords]

grid_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.TextGrid')]
snd_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.wav')]

for grid_file in grid_files:
    spk_id = os.path.splitext(grid_file)[0][0:5]
    grid_file = data_dir + grid_file
    grid = tgt.io.read_textgrid(grid_file)
    words = grid.get_tier_by_name(spk_id + ' - words')
    
    for i,interval in enumerate(words):
        start_time = np.round(interval.start_time, 5)
        end_time = np.round(interval.end_time, 5)
        dur = (end_time - start_time)
        text = interval.text
       
        grid_out = tgt.TextGrid()
        word_out = tgt.IntervalTier(0.0, dur, 'sentence')
        grid_out.add_tier(word_out)
        word_out.add_annotation(tgt.Interval(0.0, dur, text))
        
        
        snd_file_in = grid_file

        snd_file_in = re.sub('.TextGrid', '.wav', snd_file_in)
        if text in EngWords:
           tag = 'ENG'
           subfolder = 'ENG/'
        elif text not in EngWords:
             tag = 'HIN'
             subfolder = 'HIN/'

        snd_file_out = output_dir + subfolder + os.path.basename(snd_file_in).replace('.wav', '') + '_' + 'IDX'+str(i) + '_' + text + '_' + tag + '.wav'
        print('Writing...')
        print(snd_file_out)
        tfm = sox.Transformer()
        tfm.trim(start_time, start_time + dur)
        tfm.rate(16000)
        tfm.build(snd_file_in, snd_file_out)
                        
        #grid_out.add_tier(phon_out)
            
        snd_file_out = os.path.basename(snd_file_out)
        grid_file_out = re.sub('.wav', '.TextGrid', snd_file_out)
        tgt.io.write_to_file(grid_out, output_dir + grid_file_out, format='long')       
            
        #print("mother fucking code!")
        
        

