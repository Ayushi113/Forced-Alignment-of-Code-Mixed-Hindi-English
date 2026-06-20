import tgt  # textgrid tools, 
import sox  # https://pysox.readthedocs.io/en/latest/api.html
import numpy as np
import glob, re, sys, os


# note: change paths for your machine
data_dir = '/home/ayushi/Projects_2019/codemixed_analysis/Have-X/sample.chop.HE/sample1/'
#output_dir = data_dir + '/output/'
#phones_dir = data_dir + '/phones/'

EngWords = ["aɪpon", "ʋajɾles", "heɖpons"]

grid_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.TextGrid')]
snd_files = [fil for fil in os.listdir(data_dir) if fil.endswith('.wav')]

for grid_file in grid_files:
    print(grid_file)
    spk_id = os.path.splitext(grid_file)[0][0:5]
    print(spk_id)
    grid_file = data_dir + grid_file
    grid = tgt.io.read_textgrid(grid_file)
    words = grid.get_tier_by_name(spk_id + ' - words')
    print(len(words))
    timestamp_parts = []
    part_start, part_end = 0.0, 0.0
    for i, interval in enumerate(words):
        if i == len(words)-1:
           timestamp_parts.append([part_start, part_end])
        else: 
            print(i, interval.text, interval.start_time, interval.end_time)
            start_time = interval.start_time
            if words[i+1].text not in EngWords:
               part_end = interval.end_time
            elif words[i+1].text in EngWords:
                 part_end = interval.end_time
                 timestamp_parts.append([part_start, part_end])
                 print(timestamp_parts, 1)
                 part_start = interval.end_time # new part started             
                 part_end = words[i+1].end_time 

                 timestamp_parts.append([part_start, part_end])
                 part_start = part_end
                 print(timestamp_parts, 2)
    print(timestamp_parts)
    exit(0)
