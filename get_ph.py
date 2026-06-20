import sys,os
folder = sys.argv[1]
pattern = sys.argv[2]

print("These files have", pattern)
files = []
for file in os.listdir(folder):
	text_file = open(folder + file).read().splitlines()
	for line in text_file:
	    if pattern in line:
	       if file not in files:	
	          files.append(file)

for l in files:
	print(l)
'''
text = "J"
text = "f"
text = "pʰ"
text = "z"
'''
