import sys, os
fil1 = sys.argv[1]
fil2 = sys.argv[2]

#lis1 = open(fil1).read().splitlines()
#lis2 = open(fil2).read().splitlines()

lis1 = os.listdir(fil1)
lis2 = os.listdir(fil2)

inLis1 = [lin for lin in lis1 if lin not in lis2]
inLis2 = [lin for lin in lis2 if lin not in lis1]

print("The following files are in",fil1, "but not in", fil2, ":")
for i in inLis1:
	print(i)

print("Thefollowing files are in",fil2, "but not in", fil1, ":")
for i in inLis2:
	print(i)

