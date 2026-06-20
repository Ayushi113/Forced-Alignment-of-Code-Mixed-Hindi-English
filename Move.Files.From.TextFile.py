import sys,os, shutil
source_folder = sys.argv[1]
tfile = sys.argv[2]
destination_folder = sys.argv[3]

if source_folder == '' or tfile == '' or destination_folder == '':
   print("Please provide Source TextFile Destination")
   exit(0)	

if source_folder.endswith('/') and destination_folder.endswith('/'):
   print('')
elif source_folder.endswith('/') == False:
    source_folder = source_folder + '/'
elif destination_folder.endswith('/') == False:
    destination_folder = destination_folder + '/'
else:
	print('')

textfile = open(tfile).read().splitlines()
for mov_f in textfile:
	source_file = source_folder + mov_f
	destination_file = destination_folder + mov_f
	if os.path.exists(source_file):
	   shutil.copy(source_file, destination_file)
	else:
		print("No such file..", source_file)
