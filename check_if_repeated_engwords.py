import os, tgt
golden_dir = '../Evaluation.Dataset/Gold_Standard_Backup/'
eng_lex = open('../text_data/45.New.EngWords.Espeak.Rerun.txt').read().splitlines()
eng_wordList = [eng.split('\t')[0] for eng in eng_lex]

golden_gridFiles = [fil for fil in os.listdir(golden_dir) if fil.endswith('.TextGrid')]
for grid in golden_gridFiles:
    grid_file = golden_dir + grid

    text_grid = tgt.io.read_textgrid(grid_file, encoding="utf-16")    
    spk_id = os.path.splitext(grid)[0][0:5]
    
    words_tier = text_grid.get_tier_by_name(spk_id + ' - words')
    words_in_words_tier = [wd.text for wd in words_tier]
    eng_words = [wd for wd in words_in_words_tier if wd in eng_wordList]
    if len(eng_words) > len(set(eng_words)):
       print(words_in_words_tier)
       print("List has duplicates")
       print(grid)
    
    else:
        continue

    if words_tier[0].text in eng_wordList:
       print(grid)
       print(grid, "Has First words")



