big_file = open('../Have-X/new/JPz_Full.Grid.3.txt').read().splitlines()
small_file = open('../Have-X/new/All.Phonemes.10.percent.Manual.txt').read().splitlines()

big_file = [line.split('\t') for line in big_file]
small_file = [line.split('\t') for line in small_file]
print(len(small_file))
sf_ids_responses = {line[0]:line[5] for line in small_file if len(line) == 6 }
print(len(sf_ids_responses.keys()))

out = []
for line in big_file:
	if line[0] in sf_ids_responses.keys():
	   line.append(sf_ids_responses[line[0]])
	   if line not in out:
	      out.append(line)

with open('../Have-X/new/Picked.Lines.Manual3.txt', 'w') as outFile:
     for line in out:
         outFile.write('\t'.join(line))
         outFile.write('\n')

