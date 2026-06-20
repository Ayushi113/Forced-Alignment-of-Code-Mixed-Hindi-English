import re
from collections import defaultdict
PronFile = open('../text_data/Prons.Espeak.WX.Devnagari.WithID.txt').read().splitlines()

## Covert file to [ID, [SENTS]] format; strip ID of sent-number ##
PronFile = [g.split('\t') for g in PronFile]
for i in PronFile:
    i[0], i[1:] = i[0][:-3], [i[1:]]

## Get speaker specific sentences 
## https://stackoverflow.com/questions/46641477/python-group-list-of-lists
grouped = {}
for name, key in PronFile:
    grouped.setdefault(name, []).append(' '.join(key))

## Collect stats of 
