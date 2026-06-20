#Reading file:
lexicon = open('../text_data/37.One.Var.f.J.z.txt').read().splitlines()
modified_lexicon = lexicon
J_words = [[str(idx),word] for idx,word in enumerate(lexicon) if 'J' in word]

index = {}
for idx, jW in enumerate(J_words):
    orth = jW[1].split('\t')[0]
    index.setdefault(orth, set()).add('\t'.join(jW))


chunked_jWords = [list(s) for s in index.values()]

for chunk in chunked_jWords:
    print(chunk)
    chunk = [ch.split('\t') for ch in chunk]
    chunk = sorted(chunk)
    for idx, jWord in enumerate(chunk):
        #jWord = jWord.split('\t')
        jWord[1] = jWord[1] + '_' + str(idx+1)
        jEntry = jWord[1] + '\t' + jWord[2]
        modified_lexicon[int(jWord[0])] = jEntry


with open('../text_data/38.Variant-free.txt', 'w') as outFile:
     for mod in modified_lexicon:
         outFile.write(mod)
         outFile.write('\n')

















'''

#orth_pron = [line.split('\t') for line in lexicon]
skip = False
for idx, lex in enumerate(lexicon):
    
    if type(lex) == list:
    	continue
    else:
        lex = lex.split('\t')
        if idx == len(lexicon)-1:
           continue
        else:
           if 'J' in lex[0] and 'J' in lexicon[idx+1].split('\t')[0]:
              print(lex, lexicon[idx+1], '--orig')
              lexicon[idx] = [lex[0] + '_1', lexicon[idx+1].split('\t')[1]]
              lexicon[idx+1] = [lex[0] + '_2', lex[1]]
              print(lexicon[idx], lexicon[idx+1],'--updated\n')
              skip = True


with open('../text_data/23.Lexicon.With.f.J.z.variant-free.txt', 'w') as outFile:
     for line in lexicon:
     	 if type(line) == list:
     	    outFile.write('\t'.join(line))
     	    outFile.write('\n')
     	 else:
     	 	outFile.write(line)
     	 	outFile.write('\n')
'''
