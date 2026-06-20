import sys
import os

folder_one, folder_two = sys.argv[1], sys.argv[2]
print(len(os.listdir(folder_one)), len(os.listdir(folder_two)))
folder1 = os.listdir(folder_one)
folder2 = os.listdir(folder_two)

missing_from_F1 = [fil for fil in folder1 if fil not in folder2]
missing_from_F2 = [fil for fil in folder2 if fil not in folder1]

print('Missing from Folder 1:')
print(missing_from_F1)

print('Missing from Folder 2:')
print(missing_from_F2)



F1_after_removal = [fil for fil in folder1 if fil not in missing_from_F1]
F2_after_removal = [fil for fil in folder2 if fil not in missing_from_F2]

if sorted(F1_after_removal) == sorted(F2_after_removal):
   print(len(missing_from_F1), 'will be deleted from Folder1')
   print(len(missing_from_F2), 'will be deleted from Folder2')
else:
	print("Folders unequal after removal!!")
	sys.exit(0)



txt = input("Are you sure you've made backups?")

if txt == 'Yes':
   for fil1 in missing_from_F1:
   	   fil1 = folder_one + fil1
   	   os.remove(fil1)

   for fil2 in missing_from_F2:
   	   fil2 = folder_two + fil2
   	   os.remove(fil2)
elif txt == 'No':
	 print('Take backup:')
	 sys.exit(0)