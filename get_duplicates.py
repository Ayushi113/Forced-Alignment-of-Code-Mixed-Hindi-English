import collections, sys

fil = sys.argv[1]
lis = open(fil).read().splitlines()
dups = [item for item, count in collections.Counter(lis).items() if count > 1]
uniq_lis = []
for x in lis:
	if x not in uniq_lis:
	   uniq_lis.append(x)

print(dups[0:10])

print(len(set(dups)), "duplicates..")
print(len(lis), len(uniq_lis))
fil_uniq = fil.replace('.txt', '.Unique.txt')


with open(fil_uniq, 'w') as outFile:
	 for wd in uniq_lis:
	 	 outFile.write(wd)
	 	 outFile.write('\n')
