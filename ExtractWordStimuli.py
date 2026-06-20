import tgt  # textgrid tools, https://textgridtools.readthedocs.io/en/stable/api.html
import sox  # https://pysox.readthedocs.io/en/latest/api.html
import glob, re, sys

if len(sys.argv)>1:
    spkr = sys.argv[1]
else:
    print('Specify speaker as argument (e.g., subject1)')
    sys.exit(0)

data_dir = '/home/ayushi/Projects_2019/codemixed_analysis/audio_data/'
snd_dir  = data_dir + spkr +'/wavs/'
grid_dir = data_dir + spkr +'/textgrids/'

grid_files = glob.glob(grid_dir +'*.TextGrid')
for grid_file in grid_files:
    grid = tgt.io.read_textgrid(grid_file)
    tier = grid.get_tier_by_name('sentence - words')
    for i,interval in enumerate(tier):
        start_time = interval.start_time
        end_time = interval.end_time
        text = interval.text
        if not re.match('[nml][iaeu]', text):
            continue
	else:
	   print text
        
        snd_file_in = grid_file
        snd_file_in = re.sub('/textgrids/', '/wavs/', snd_file_in)
        snd_file_in = re.sub('.TextGrid', '.wav', snd_file_in)

        snd_file_out = snd_file_in
        snd_file_out = re.sub('/wavs/', '/NV_sequences/', snd_file_out)

        tfm = sox.Transformer()
        tfm.trim(start_time, end_time)
        tfm.build(snd_file_in, snd_file_out)
