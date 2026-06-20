import tgt  # textgrid tools, https://textgridtools.readthedocs.io/en/stable/api.html
import sox  # https://pysox.readthedocs.io/en/latest/api.html
import numpy as np
import glob, re, sys, os

if len(sys.argv)>1:
    spkr = sys.argv[1]
else:
    print('Specify speaker as argument (e.g., subject1)')
    sys.exit(0)

# note: change paths for your machine
data_dir = '/home/ayushi/Projects_2019/codemixed_analysis/word_level/montreal/'
snd_dir  = data_dir + spkr +'/wavs/'
grid_dir = data_dir + spkr +'/textgrids/'
words_dir = data_dir + spkr +'/words/'

grid_files = os.listdir(grid_dir)
for grid_file in grid_files:
    grid_file = grid_dir + grid_file
    grid = tgt.io.read_textgrid(grid_file)
    words = grid.get_tier_by_name('sentence - words')
    
    for i,interval in enumerate(words):
        start_time = np.round(interval.start_time, 5)
        end_time = np.round(interval.end_time, 5)
        dur = (end_time - start_time)
        text = interval.text
       
        grid_out = tgt.TextGrid()
        word_out = tgt.IntervalTier(0.0, dur, 'sentence - words')
        grid_out.add_tier(word_out)
        word_out.add_annotation(tgt.Interval(0.0, dur, text))
        
        
        #tgt.io.write_to_file(grid_out, grid_file_out, format='long')              
        #grid_out = tgt.TextGrid()
        snd_file_in = grid_file
        snd_file_in = re.sub('textgrids', 'wavs', snd_file_in)
        snd_file_in = re.sub('.TextGrid', '.wav', snd_file_in)
        snd_file_out = words_dir + text + '_' + str(i) + '_' + os.path.basename(snd_file_in)

        tfm = sox.Transformer()
        tfm.trim(start_time, start_time + dur)
        tfm.rate(16000)
        tfm.build(snd_file_in, snd_file_out)
                        
        #grid_out.add_tier(phon_out)
            
        snd_file_out = os.path.basename(snd_file_out)
        grid_file_out = re.sub('.wav', '.TextGrid', snd_file_out)
        tgt.io.write_to_file(grid_out, words_dir + grid_file_out, format='long')       
            
        print("mother fucking code!")
        
        

