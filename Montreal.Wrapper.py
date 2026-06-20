import os,subprocess
sourcePath = '/home/ayushi/Projects_2020/ToStackBJan/audio_files/'
lexiconPath = '/home/ayushi/Projects_2020/ToStackBJan/text_data/18.Montreal.Lexicon.txt'

for speaker in os.listdir(sourcePath):
    inpDir = sourcePath + speaker
    outpDir = inpDir + '_montreal'
    #subprocess.run(['cd', '/home/ayushi/Tools/montreal-forced-aligner_linux/montreal-forced-aligner'])
    subprocess.run(['./bin/mfa_train_and_align', inpDir, lexiconPath, outpDir], cwd='/home/ayushi/Tools/montreal-forced-aligner_linux/montreal-forced-aligner')
