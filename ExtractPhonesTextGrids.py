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
data_dir = '/home/ayushi/Projects_2019/codemixed_analysis/audio_data/'
snd_dir  = data_dir + spkr +'/sample_fils/wavs/'
grid_dir = data_dir + spkr +'/sample_fils/textgrids/'
output_dir = data_dir + spkr + '/sample_fils/output/'
phones_dir = data_dir + spkr + '/sample_fils/phones/'


grid_files = os.listdir(grid_dir)
for grid_file in grid_files:
    grid_file = grid_dir + grid_file
    grid = tgt.io.read_textgrid(grid_file)
    words = grid.get_tier_by_name('sentence - words')
    print(words)
    #exit(0)

    phones = grid.get_tier_by_name('sentence - phones')
    #phone_annotations = phones.annotations

    for i,interval in enumerate(words):
        start_time = np.round(interval.start_time, 5)
        end_time = np.round(interval.end_time, 5)
        dur = (end_time - start_time)
        text = interval.text
        if not re.match('.*[nml][iaeu].*', text):
            print("no nasal in the required formant...\n\n")
            continue
        phone_annotations = phones.get_annotations_between_timepoints(start_time, end_time, left_overlap=False, right_overlap=False)
        

        snd_file_in = grid_file
        snd_file_in = re.sub('textgrids', 'wavs', snd_file_in)
        snd_file_in = re.sub('.TextGrid', '.wav', snd_file_in)
        snd_file_out = output_dir + text + '_' + str(i) + '_' + os.path.basename(snd_file_in)
        print(snd_file_out)
        
        tfm = sox.Transformer()
        tfm.trim(start_time, start_time + dur)
        tfm.rate(16000)
        tfm.build(snd_file_in, snd_file_out)


        grid_out = tgt.TextGrid()
        word_out = tgt.IntervalTier(0.0, dur, 'sentence - words')
        phon_out = tgt.IntervalTier(0.0, dur, 'sentence - phones')

        grid_out.add_tier(phon_out)
        grid_out.add_tier(word_out)        
        word_out.add_annotation(tgt.Interval(0.0, dur, text))        
        durn_prev = 0.0
        for ph, phinterval in enumerate(phone_annotations):
            start = np.round(phinterval.start_time, 5)
            end = np.round(phinterval.end_time, 5)            
            durn = np.round((end - start), 5)
            txt = phinterval.text 
            print(interval, phinterval, start, end, durn, durn_prev)           
            if ph == 0:
               phon_out.add_annotation(tgt.Interval(0.0, durn, txt))
               durn_prev = durn              
            else:
               end = durn_prev + durn
               phon_out.add_annotation(tgt.Interval(durn_prev, end, txt))
               durn_prev = durn_prev + durn
                 
  
            print("mother fucking code!")
        
        snd_file_out = os.path.basename(snd_file_out)
        grid_file_out = re.sub('.wav', '.TextGrid', snd_file_out)
        tgt.io.write_to_file(grid_out, output_dir + grid_file_out, format='long')

