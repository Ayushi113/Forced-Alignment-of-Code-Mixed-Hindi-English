import os,sys
data_dir = '../variation_GRID/'
lis_files = open('../text_data/Unmatched.TextGrids.txt').read().splitlines()
lis_files = list(set(lis_files))

for subdir in os.listdir(data_dir):
	unmatched = [tgx for tgx in os.listdir(data_dir + subdir) if tgx in lis_files]
	for tgx in unmatched:
		os.remove(data_dir + subdir + '/' + tgx)


