import random,sys
fil = sys.argv[1]
fil_list = open(fil).read().splitlines()

rand_n = int(0.1* len(fil_list))

selected_list = random.sample(fil_list, rand_n)
output_file = fil.replace('.txt', '.10.percent.txt')

with open(output_file, 'w') as outFile:
     for tg in selected_list:
         outFile.write(tg)
         outFile.write('\n')
