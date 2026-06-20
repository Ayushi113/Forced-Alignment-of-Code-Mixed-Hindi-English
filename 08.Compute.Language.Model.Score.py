#source: https://yidatao.github.io/2017-05-31/kenlm-ngram/
import kenlm
lexModel = kenlm.Model('/home/ayushi/Tools/kenlm/corpus/Source.Rhoticized.Pron.arpa')
pronVars = open('../text_data/28.Rhotic.EnglishWords.With.Pron.Variants.txt').read().splitlines()
def convert_to_dic(lis):
    dic = {word.split('\t')[0] : (word.split('\t')[1]).strip().split(',') for word in lis}
    return dic
pronVarsDic = convert_to_dic(pronVars)

for orth, prons in pronVarsDic.items():
	pronWscores = []
	for prv in prons:
		prv_sc = prv + '|' + str(lexModel.score(prv)) + '|' + str(lexModel.perplexity(prv))
		print(orth, '---', prv_sc)
		pronWscores.append(prv_sc)
	pronVarsDic[orth] = ','.join(pronWscores)

with open('../text_data/29.Pron.Variants.With.LM.Scores.txt', 'w') as f:
    [f.write('{0}\t{1}\n'.format(key, value)) for key, value in pronVarsDic.items()]
