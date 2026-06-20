#Source: https://stackoverflow.com/questions/8280250/how-to-open-files-given-as-command-line-arguments-in-python
from __future__ import print_function
import nltk
from nltk.tokenize import word_tokenize
import sys, re
fin = open(sys.argv[1]).read().splitlines()
tokenized = []
for line in fin:
         line = re.sub('[,.।:S]', '', line)
         tokens = word_tokenize(line)
         tokens = [tok.lower() for tok in tokens]
         [tokenized.append(tok) for tok in tokens]
tokenized = sorted(set(tokenized))

with open('Tokenized.File.txt', 'w') as fout:
     for to in tokenized:
     	 fout.write(to)
     	 fout.write('\n')
