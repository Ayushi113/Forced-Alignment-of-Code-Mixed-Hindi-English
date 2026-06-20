import os,tgt

golden_dir = '../Evaluation.Dataset/textgrdisonly/'
grids = [fil for fil in os.listdir(golden_dir) if fil.endswith('.TextGrid')]
for gridFile in grids:
    print(gridFile, type(gridFile))
    fil = tgt.io.read_textgrid(golden_dir + gridFile)
    print(fil)
    #fil = [x.decode('utf-16') for x in fil]
    print(fil)
    #with open(golden_dir + gridFile.replace('.txt', '.TextGrid'), 'w') as outGrid:
    #     for line in fil:

    #          outGrid.write(line.encode('utf-8'))
    #          outGrid.write('\n')