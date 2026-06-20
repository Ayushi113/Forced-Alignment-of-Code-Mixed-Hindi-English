import tgt
import os
golden_dir = '../Evaluation.Dataset/Gold_Sample/'
aligned_by_MonoEng = '../Evaluation.Dataset/From_EngMono/'
aligned_by_MonoHin = '../Evaluation.Dataset/From_HinMono/'

eng_lex = open('../text_data/45.New.EngWords.Espeak.txt').read().splitlines()
eng_wordList = [eng.split('\t')[0] for eng in eng_lex]

golden_gridFiles = [fil for fil in os.listdir(golden_dir) if fil.endswith('.TextGrid')]
monoEng_gridFiles = [fil for fil in os.listdir(aligned_by_MonoEng)]
monoHin_gridFiles = [fil for fil in os.listdir(aligned_by_MonoHin)]

def compare_phone_level(GF_pair, gold_grid, isSpk, mono_dir):
    print(GF_pair[0], GF_pair[1])
    gold_word_start = GF_pair[0].start_time
    gold_word_end = GF_pair[0].end_time

    spk_id = os.path.splitext(GF_pair[1])[0][0:5]
    gold_phones_tier = gold_grid.get_tier_by_name(spk_id + ' - phones')
    gold_required_phones = gold_phones_tier.get_annotations_between_timepoints(gold_word_start, gold_word_end, left_overlap=False, right_overlap=False)

    aligned_gridWord = aligned_by_MonoEng + GF_pair[1]
    aligned_gridWord = tgt.io.read_textgrid(aligned_gridWord)
    
    #1. Get list of phones in word - GOLD
    if isSpk:
       aligned_phones_tier = aligned_gridWord.get_tier_by_name(spk_id + ' - phones')
    else:
        aligned_phones_tier = aligned_gridWord.get_tier_by_name('sentence - phones')

    print(gold_required_phones, '\n', aligned_phones_tier, '\n\n')


	#2. Get list of phones in word - ALIGNED






def evaluate(golden_grids, mono_X, isSpk):
    for m_ann in golden_grids:
    	
        grid_file = golden_dir + m_ann   
        print(grid_file)
        grid = tgt.io.read_textgrid(grid_file)
        if isSpk:
           spk_id = os.path.splitext(m_ann)[0][0:5]
           words = grid.get_tier_by_name(spk_id + ' - words')
        else:
        	words = grid.get_tier_by_name('sentence - words')

        eng_in_grid = [wd for wd in words if wd.text in eng_wordList]

        m_basename = m_ann.replace('.TextGrid', '')
        to_eval = [grid for grid in mono_X if m_basename in grid]
        
        gold_vs_forced = []
        for gold_word in eng_in_grid:
        	for alig_word in to_eval:
        		if gold_word.text in alig_word:
        		   gold_vs_forced.append([gold_word, alig_word])

        for pair in gold_vs_forced:
        	error_per_phone = compare_phone_level(pair, grid, isSpk, mono_X)
        	#exit(0)


        

        #print(eng_in_grid)
        #print(to_eval)
        #print('\n\n')
        #exit(0)



evaluate(golden_gridFiles, monoEng_gridFiles, True)

