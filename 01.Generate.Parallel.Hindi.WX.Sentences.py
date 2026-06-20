import sys, string
## Open file and convert them to key:val pairs
devnagri_prompts = open('../text_data/05.Parallel.WX.Devnagri.txt').read().splitlines()
ID_file = open('../text_data/06.WX.Prompts.WithID.txt').read().splitlines()
devnagri_prompts = [line.split('\t') for line in devnagri_prompts]
ID_file = [line.split('\t') for line in ID_file]
devn_WX = {item[0]:item[1] for item in devnagri_prompts}
ID_WX = {item[0]:item[1] for item in ID_file}


## Compare key with value. Append to list.
groups = []
for key1, val1, in ID_WX.items():
    if val1 in devn_WX.keys():
    	tup = key1 + '\t' + devn_WX[val1]
    	groups.append(tup)
    else:
    	print(val1, key1, "---doesn't exist")
        
with open('../text_data/07.Devnagri.WithID.txt', 'w') as outfile:
         print("Say bye-bye to WX -- got the IDs now!")
         for lin in groups:
             outfile.write(lin)
             outfile.write('\n')

           


