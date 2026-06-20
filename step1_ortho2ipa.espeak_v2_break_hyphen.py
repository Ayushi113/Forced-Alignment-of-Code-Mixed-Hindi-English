#!/usr/bin/env python
# -*- coding: utf-8 -*-
from __future__ import division
'''
Transcrib ortho using espeak
#1. Removed hyphen-words catch'
#2. Removed tempfiles catch
'''

import codecs,os
import subprocess

language_name = 'Hindi'
language_code = 'hi'
corpus_name = 'Hindi_Blog'
inputfile = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/WordsPBCMUnique.txt').read().splitlines()
inputfile = open('/home/ayushi/Projects_2019/codemixed_analysis/text_data/WordsPBCMUnique-IPA.txt', 'wb')

words = [i.rstrip('\r\n') for i in inputfile]

def g2p(g2pin,g2pout):
    try:
        command = "espeak -f " + g2pin + ' --phonout="' + g2pout + '" --ipa=3 -v "hindi" -q'  
        p=subprocess.Popen(command, shell=True,stdout=subprocess.PIPE)            
        p.wait()
        out, err = p.communicate()
    except:
        out = 'except'
   
    return out





ortho_ipa = []

tot = len(words)
word_store = []
counter = 0

#skip_words = ['itd','śp'] # do them one by one?
skip_words = []
g2pin = os.path.dirname(inputpath) + '/word4g2p.tmp'
g2pout = os.path.dirname(inputpath) + '/word4g2p.out.tmp'

f_out = codecs.open(inputpath + '.espeak.break.hyphen.ipa.out','a','utf-8')
    

count_size = 1
for nr,word in enumerate(words):

    word_store.append(word)
    counter += 1
    ##print counter    
    
    if counter == count_size or nr == tot - 1:
        
        with codecs.open(g2pin,'w','utf-8') as f:
            f.writelines(['\n'.join(word_store)])
    
        out = g2p(g2pin,g2pout)
	
	try:    
	    with codecs.open(g2pout, 'r','utf-8') as f:
		g2poutlines = f.readlines()
	except:
            skip_words += word_store
            word_store = []
            counter = 0
            continue	    
	    
        g2poutlines = [i.rstrip('\r\n') for i in g2poutlines]
        g2poutlines = ' '.join(g2poutlines)
        ipaouts = g2poutlines.strip().split(' ')
        if len(ipaouts) != count_size:
            skip_words += word_store
            word_store = []
            counter = 0
            continue
        
        ipaouts = [i.replace('_',' ').strip() for i in ipaouts]
        for nr,ipaout in enumerate(ipaouts):
            ortho_ipa.append((word_store[nr],ipaout))
        word_store = []
        counter = 0
    ortho_ipa_lines = [k + '\t' + v for k,v in ortho_ipa]
    f_out.write(ortho_ipa_lines[0] + '\n')
    ortho_ipa = []
    ortho_ipa_lines = []

with codecs.open(inputpath + '.espeak.break.hyphen.ipa.out','r','utf-8') as f:
    donewords = f.readlines()
    
donewords = [i.split('\t')[0] for i in donewords]

skip_words = list(set(words) - set(donewords))


if len(skip_words) != 0:
    ortho_ipa.append(('skip_word','start here'))

not_trans_able = []    
for word in skip_words:

    with codecs.open(g2pin,'w','utf-8') as f:
        f.writelines(['\n'.join([word])])

    out = g2p(g2pin,g2pout)
    try:    
	with codecs.open(g2pout, 'r','utf-8') as f:
	    g2poutlines = f.readlines()
    except:
	not_trans_able += word
	#word_store = []
	#counter = 0
	continue	
    
    #with codecs.open(g2pout, 'r','utf-8') as f:
        #g2poutlines = f.readlines()
    g2poutlines = [i.rstrip('\r\n') for i in g2poutlines]
    ipaout = ' '.join(g2poutlines)
    #ipaouts = g2poutlines.strip().split(' ')

    
    
    #ipaout = g2poutlines[0]
    
    ortho_ipa.append((word,ipaout.replace('_',' ').strip()))
    
    ortho_ipa_lines = [k + '\t' + v for k,v in ortho_ipa]
    f_out.write(ortho_ipa_lines[0] + '\n')
    ortho_ipa = []
    ortho_ipa_lines = []    

#print '\n'.join(not_trans_able)


