#######################################################################################################
# Description: This script opens and closes every pair of .wav and .TextGrid file in a given directory#
# Author: CW (2018) and AP (2019)
tier = 2


wavdir$ = "/home/ayushi/Projects_2019/codemixed_analysis/Have-X/J/wavs"
griddir$ = "/home/ayushi/Projects_2019/codemixed_analysis/Have-X/J/textgrids"


myregex$ = "08_SP_.*"
appendInfoLine: myregex$


Create Strings as file list... list 'wavdir$'/*.wav
nFiles = Get number of strings

for ifile to nFiles
	select Strings list
	filename$ = Get string... ifile
	basename$ = filename$ - ".wav"
	soundfile$ = wavdir$ + "/" + basename$ + ".wav"
	gridfile$ = griddir$ + "/" + basename$ + ".TextGrid"

	#if index_regex(basename$,myregex$) and fileReadable(soundfile$) and fileReadable(gridfile$)
        if fileReadable(soundfile$) and fileReadable(gridfile$)
		Read from file... 'wavdir$'/'basename$'.wav
		Read from file... 'griddir$'/'basename$'.TextGrid
	        appendInfoLine:"Reading file:" 
                appendInfoLine: basename$
	
		plus Sound 'basename$'
		View & Edit
		pause edit!
	
		######################################### YOUR TextGrid IS SAVED HERE ############################ 
		select TextGrid 'basename$'
		Save as text file... 'griddir$'/'basename$'.TextGrid

		select all
		minus Strings list
		Remove
	endif
endfor

select all
Remove
