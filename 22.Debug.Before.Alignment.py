var_free_lex = open('../text_data/38.Variant-free.txt').read().splitlines()
var_free_dict = {vf.split('\t')[0]:vf.split('\t')[1] for vf in var_free_lex}

