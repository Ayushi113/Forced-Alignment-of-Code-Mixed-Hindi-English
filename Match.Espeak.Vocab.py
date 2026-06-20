#!/usr/bin/env python
# -*- coding: utf-8 -*-
import csv
ParallelFile = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/DevnEspeakWithIDSentences.txt').read().splitlines()
FullLexicon = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/MainLexicon.Full.Vocab.txt').read().splitlines()

parFile = [line.split('\t') for line in ParallelFile]
parDict = {item[0]: item[1] for item in parFile}
print(len(parDict.keys()))

lexicon = [line.split('\t') for line in FullLexicon]
lexDict = {item[0]: item[1] for item in lexicon}

#print(lexDict)
for idx, sent in  parDict.items():
	sent = sent.split(' ')
	espeak = []
	for word in sent:
		if word not in lexDict.keys():
		   print("check this word:", word)
		   espeak.append(word)
		else:
		    word_pron = lexDict[word]
		    #print(idx, word, word_pron)
		    word_pron = word_pron.split(' ')
		    espeak.append(''.join(word_pron))
	sentpron = ' '.join(sent) + '\t' + ' '.join(espeak)
	parDict[idx] = sentpron

print(len(parDict.keys()))

w = csv.writer(open("output.csv", "w"))
for key, val in parDict.items():
    w.writerow([key, val])
