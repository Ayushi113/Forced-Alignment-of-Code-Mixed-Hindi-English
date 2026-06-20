import sys,os
if sys.argv[1]:
   inFile = sys.argv[1]
else:
	print("File missing..")

fil = open(inFile).read().splitlines()
charset = []
for word in fil:
	word = word.split(' ')
	for ph in word:
		charset.append(ph)

charset = sorted(list(set(charset)))
print(os.path.splitext(inFile)[0] + '.Charset.txt')

outFile = os.path.splitext(inFile)[0] + '.Charset.txt'
with open(outFile, 'w') as f:
	for ch in charset:
		f.write(ch)
		f.write('\n')

