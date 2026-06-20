all_vars_lex = open('../text_data/37.All.Vars.ph.f.J.z.txt').read().splitlines()
all_vars_lex = sorted(list(set(all_vars_lex)))
all_vars_lex = [var.split('\t') for var in all_vars_lex]

var_free_lex = []
for orth_pron in all_vars_lex:
    if 'P' in orth_pron[0] and 'z' in orth_pron[0]:
        if 'f' in orth_pron[1] and 'z' in orth_pron[1]:
           var_free_lex.append(orth_pron)
        else:
           continue
    elif 'P' in orth_pron[0] and 'z' not in orth_pron[0]:
         if 'f' in orth_pron[1]:
            var_free_lex.append(orth_pron)
         else:
         	 continue
    elif 'z' in orth_pron[0] and 'J' not in orth_pron[0]:
         if 'z' in orth_pron[1]:
            var_free_lex.append(orth_pron)
         else:
           continue
    else:
    	var_free_lex.append(orth_pron)

with open('../text_data/37.One.Var.f.J.z.txt', 'w') as outFile:
     for var in var_free_lex:
     	 outFile.write('\t'.join(var))
     	 outFile.write('\n')



