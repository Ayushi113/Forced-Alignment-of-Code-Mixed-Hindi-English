import os
info_dir = '../text_data_II/Info_Files/'
updated_info_dir = '../text_data_II/Info_Files_Updated/'
info_files = os.listdir(info_dir)

vowels = ['a','a3','ɪ','ə','e','e3','i','u','ʊ','o3','o','ɛ','i3','ɔ','ɛ3','u3','ɔ3']
consonants = ['j','z','c','n','s','ɾ','f','ŋ','ɡ','h','ʋ','k','kʰ','l','m','n2','p','y','t1','d1','ʈ','b','ɖ','ʃ','ʈʰ','bʰ','t12','t1ʰ','d1ʰ','ɾ4','Jʰ','p2','ʂ','m2','s2','ɡ2','d12','ɳ','k2','c2','l2','ɖ2','t2','ɡʰ','ɾ2','h2','ɖʰ','ɲ','cʰ','ʈ2','J2','z2','ʈʰ2','b2','q','x','y2']
Both = []
for fil in info_files:
	filename = fil
    title = open(info_dir + fil).read().splitlines()[0]
    new_title = title.split('\t').insert(7, 'Both').insert(8, 'Left').insert(9, 'Right')
    fil = open(info_dir + fil).read().splitlines()[1:] #exclude title
    new_fil = []
    for line in fil:
        line = line.split('\t')
        print(line[3], line[4])
        if line[3] in vowels and line[4] in vowels:
           context = 'V_V'
        elif line[3] in vowels and line[4] in consonants:
             context = 'V_C'
        elif line[3] in consonants and line[4] in vowels:
         context = 'C_V'
        elif line[3] in consonants and line[4] in consonants:
         context = 'C_C'
        elif line[3] == '#' and line[4] in consonants:
         context = '#_C'
        elif line[3] == '#' and line[4] in vowels:
         context = '#_V'
        elif line[3] in consonants and line[4] == '#':
         context = 'C_#'
        elif line[3] in vowels and line[4] == '#':
         context = 'V_#'
        elif line[3] in '#' and line[4] == '#':
         context = '#_#' 
        else:
            context = 'something crazy'
        line.insert(7, context)

        if line[3] in vowels:
           left = 'V_'
        elif line[3] in consonants:
             left = 'C_'
        elif line[3] == '#':
             left = 'LBnD'
        line.insert(8, left)

        if line[4] in vowels:
           right = '_V'
        elif line[4] in consonants:
             right = '_C'
        elif line[4] == '#':
             right = 'RBnD'
        line.insert(9, right)

        

        new_fil.append(line)
        with 

    

