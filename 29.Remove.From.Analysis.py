import tgt, os
source_dir = '../Evaluation.Dataset/Gold_Standard/'
eng_words = open('../text_data/45.New.EngWords.Espeak.txt').read().splitlines()
eng_wordlist = [eng.split('\t')[0] for eng in eng_words]
Ambiguous = open('../text_data/46.New.Part.H.Part.E.Espeak.txt').read().splitlines()
ambig_words = [wd.split('\t')[0] for wd in Ambiguous]

eng_wordlist = [wd for wd in eng_wordlist if wd not in ambig_words]
wavs = [wav for wav in os.listdir(source_dir) if wav.endswith('.wav')]
grids = [grid for grid in os.listdir(source_dir) if grid.endswith('.TextGrid')]
count = 0
for wav, grid in zip(sorted(wavs), sorted(grids)):
    grid_File = source_dir + grid
    wav_File = source_dir + wav
    text_grid = tgt.io.read_textgrid(grid_File, encoding="utf-16")
    spk_id = os.path.splitext(grid)[0][0:5]

    words_tier = text_grid.get_tier_by_name(spk_id + ' - words')
    words_text = [wd.text for wd in words_tier]
    eng_words = [wd for wd in words_text if wd in eng_wordlist]

    #print(len(eng_words), len(set(eng_words)))
    if len(eng_words) > len(set(eng_words)):
       os.remove(grid_File)
       os.remove(wav_File)
       print(grid)
       count = count + 1
    elif len(eng_words) == len(set(eng_words)):
    	   continue
         #print('All okay!')

print(count)


