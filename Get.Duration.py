fil = open('../durations_wavs.txt').read().splitlines()
fil = [float(f) for f in fil]
print(sum(fil))