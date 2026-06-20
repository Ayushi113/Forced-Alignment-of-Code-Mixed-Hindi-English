import pandas as pd
lexicon = open('../text_data_II/44.Complete.Lexicon.Final.txt').read().splitlines()
lex_pron = [word.split('\t')[1] for word in lexicon]

phonemes = []

for pron in lex_pron:
    pron = pron.split(' ')
    for ph in pron:
        if ph not in phonemes:
           phonemes.append(ph)
print(len(phonemes))

class phoneme():
      label = 'NA'
      seg_type = 'NA'
      height = 'NA'
      backness = 'NA'
      roundedness = 'NA'
      nasal_oral = 'NA'
      manner = 'NA'
      place = 'NA'
      voicing = 'NA'
      aspiration = 'NA'
      geminate = 'NA'

vowels = ['a','a3','ɪ','ə','e','e3','i','u','ʊ','o3','o','ɛ','i3','ɔ','ɛ3','u3','ɔ3']
consonants = ['J','z','c','n','s','ɾ','f','ŋ','ɡ','h','ʋ','k','kʰ','l','m','n2','p','y','t1','d1','ʈ','b','ɖ','ʃ','ʈʰ','bʰ','t12','t1ʰ','d1ʰ','ɾ4','Jʰ','p2','ʂ','m2','s2','ɡ2','d12','ɳ','k2','c2','l2','ɖ2','t2','ɡʰ','ɾ2','h2','ɖʰ','ɲ','cʰ','ʈ2','J2','z2','ʈʰ2','b2','q','x','y2']

for ph in phonemes:
    print('The phoneme is:', ph, '\n')
    ph_desc = phoneme()
    ph_desc.label = ph
    if ph in vowels:
       ph_desc.seg_type = 'vowel'
       ph_desc.height = input('Height:\nIs this a High, Low or Mid vowel?\n')
       ph_desc.backness = input('Front/Backness:\nIs this a Front, Central or Back vowel?\n')
       ph_desc.rounded = input('Roundedness:\nIs this a Rounded or an Unrounded vowel?\n')
       ph_desc.nasal_oral = input('Nasality:\nIs this a Nasal or an Oral vowel?\n')
       ph_desc.manner = 'NA'
       ph_desc.place = 'NA'
       ph_desc.aspiration = 'NA'
       ph_desc.geminate = 'NA'
    elif ph in consonants:
         ph_desc.seg_type = 'consonant'
         ph_desc.height = 'NA'
         ph_desc.backness = 'NA'
         ph_desc.rounded = 'NA'
         ph_desc.nasal_oral = 'NA'
         ph_desc.manner = input('Manner of Articulation?:\nIs this a Stop, Nasal, Trill, Tap/Flap, Fricative, Lateral-Fricative, Approximant, or a Lateral-Approximant?\n')
         ph_desc.place = input('Place of Articulation?:\nIs this a Bilabial, Labiodental, Dental, Alveolar, Postalveolar, Retroflex, Palatal, Velar, Uvular, Pharyngeal, or a Glottal?\n')
         ph_desc.voicing = input('Voicing type?:\nIs this a Voiced or an Unvoiced consonant?\n')
         ph_desc.aspiration = input('Aspirated:\nIs this an Aspirated or an Unaspirated consonant?\n')
         ph_desc.geminate = input('Geminate or not?:\nIs this an Geminate or non-geminate consonant?\n')
    #ph_description.append(ph)



phonemes_description = []



for ph in phonemes:
    ph_lab = ph
    ph = phoneme()
    ph.label = ph_lab
    description = []
    if ph_lab in vowels:
       ph.seg_type = 'vowel'

       description = [ph.label.lower(), ph.seg_type, ph.height, ph.backness, ph.roundedness, ph.nasal_oral, ph.manner, ph.place, ph.voicing, ph.aspiration, ph.geminate]
    elif ph_lab in consonants:
         ph.seg_type = 'consonant'
         description = [ph.label.lower(), ph.seg_type, ph.height, ph.backness, ph.roundedness, ph.nasal_oral, ph.manner, ph.place, ph.voicing, ph.aspiration, ph.geminate]

    description = [feat.strip().lower() for feat in description if feat != 'NA']
    phonemes_description.append(description)



phonemes_DF = pd.DataFrame(phonemes_description, columns=['Phone', 'SegmentType', 'V.Height', 'V.Backness', 'V.Roundedness', 'V.Nas.Oral', 'Manner', 'Place', 'Voicing', 'Aspiration', 'Gemination']) 

print(phonemes_DF)

phonemes_DF.to_csv('../text_data_II/Phoneme.Chart.txt', index=False, sep='\t')

