import os,sys
import tgt
import librosa
# Change this every time
#speaker = sys.argv[1]
# Get list of files without extension
audio_path = '../audio_files/audio_files_for_variation/wavs' #+ speaker
audio_list = [os.path.join(dp, f) for dp, dn, filenames in os.walk(audio_path) for f in filenames if os.path.splitext(f)[1] == '.wav']
filenames = [os.path.splitext(os.path.basename(fil))[0] for fil in audio_list]

# Get list of speaker IDs
text = '../text_data/Parallel.Devn.Espeak.WithID.Cleaned.Diacritics.txt'
text_fil = open(text).read().splitlines()
speaker_IDS = [lin.split('\t') for lin in text_fil]
speaker_IDS = {item[0]:item[1] for item in speaker_IDS}
#print(speaker_IDS, len(speaker_IDS.keys()))
count = 0
# Compare speaker IDs with Audio
for spk in filenames:
    for spkID, sent in speaker_IDS.items():
        spkID = spkID.strip()
        if spk == spkID:
            #print(spk)
            textgrid = tgt.TextGrid()
            start = 0.0
            duration = librosa.get_duration(filename=audio_path + '/' + spk + '.wav')
            sent_tier = tgt.IntervalTier(start, duration, 'sentence')
            sent_ann = speaker_IDS[spkID+' ']
            count = count + 1
            #print(sent_ann)
            sent_tier.add_annotation(tgt.Interval(start, duration, sent_ann))
            textgrid.add_tier(sent_tier)
            tgtName = audio_path + '/' + spk + '.TextGrid'
            tgt.io.write_to_file(textgrid, tgtName, format='long', encoding='utf-8')
        else:
            print(spk, "not equal")

print(count)

