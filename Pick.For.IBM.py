import os
import shutil

ToTextGrids = open('../text_data/40.To.TextGrids.Var-free.txt').read().splitlines()
DevFile = open('../text_data/07.Devnagri.With.ID.Normed_PG_Numerals.txt').read().splitlines()
WavFiles = os.listdir('../audio_files/audio_files_for_variation/wavs/')
outWavFiles = '../audio_files/audio_files_for_variation/For.IBM/wavs/'
Espeak_Dict = {spk.split('\t')[0]:spk.split('\t')[1] for spk in ToTextGrids}
Dev_Dict = {spk.split('\t')[0]:spk.split('\t')[1] for spk in DevFile}

Dev_TextGrids = {}

for spk,sent in Espeak_Dict.items():
    print(Dev_Dict[spk])
    Dev_TextGrids[spk] = Dev_Dict[spk] + ' ।'
'''
for spk in Espeak_Dict.keys():
    spk_file = spk + '.wav'
    if spk_file in WavFiles:
       shutil.copy('../audio_files/audio_files_for_variation/wavs/' + spk_file, '../audio_files/audio_files_for_variation/For.IBM/wavs/' + spk_file)
'''
with open('../text_data/50.Devnagri.Prompts.txt', 'w') as outFile:
	 for key, value in Dev_TextGrids.items():
	     outFile.write(key + '\t' + value)
	     outFile.write('\n')
