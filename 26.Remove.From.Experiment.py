import os
source_dir = '../For.Pamir.Exp.I/output_chunks_rerun/'
target_dir = '../For.Pamir.Exp.I/output_chunks_separated/'
Ambiguous = open('../text_data/46.New.Part.H.Part.E.Espeak.txt').read().splitlines()
Ambig_Words = [wd.split('\t')[0] for wd in Ambiguous]
print(Ambig_Words)
for fil in os.listdir(source_dir):	
	for wd in Ambig_Words:
		if wd in fil:
		   os.remove(source_dir + fil)

