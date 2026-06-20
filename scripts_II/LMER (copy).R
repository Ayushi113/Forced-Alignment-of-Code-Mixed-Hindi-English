setwd("~/Projects_2019/codemixed_analysis/scripts_II")
library(lmerTest)
library(stringr)
library("plyr")
library(sjPlot)
library(sjmisc)
library(ggplot2)
# What does the X look like in terms of predicted values

Phoneme_Chart = read.csv('../text_data_II/Phoneme.Chart.PG.txt', sep = '\t', header = TRUE, na.strings="")
# Code-mixed Sentences:
Gold_Data = read.csv('../text_data_II/Info_Files_WordTrain/Isolated/ENG-W_Gold_Isolated.txt', sep = '\t', header = TRUE, na.strings="")
MFA_Data = read.csv('../text_data_II/Info_Files_WordTrain/Isolated/ENG-W_MFA_Isolated.txt', sep = '\t', header = TRUE, na.strings="")

Gold_Data$MidPoint = (Gold_Data$Right + Gold_Data$Left)/2
MFA_Data$MidPoint = (MFA_Data$Right + MFA_Data$Left)/2
MFA_Data$Error = abs(Gold_Data$MidPoint - MFA_Data$MidPoint)*1000
MFA_Data$ErrorLog = log10(MFA_Data$Error+1)
MFA_Data$Speaker = substr(MFA_Data$TextGrid, 0, 5)
MFA_Data = ddply(MFA_Data, .(Speaker), function(x){x$scaled.Error = scale(x$Error)
return(x)})


Merged_Target = merge(MFA_Data, Phoneme_Chart, by = "Phone")
View(Merged_Target)

# cleaning up cons df
Merged_Target_Consonants = Merged_Target[Merged_Target$SegmentType == 'consonant',]
Merged_Target_Consonants$Manner = droplevels(Merged_Target_Consonants$Manner)
contrasts(Merged_Target_Consonants$Manner)
Merged_Target_Consonants$Place = droplevels(Merged_Target_Consonants$Place)
contrasts(Merged_Target_Consonants$Place)
Merged_Target_Consonants$Voicing = droplevels(Merged_Target_Consonants$Voicing)
contrasts(Merged_Target_Consonants$Voicing)
Merged_Target_Consonants$Aspiration = droplevels(Merged_Target_Consonants$Aspiration)
contrasts(Merged_Target_Consonants$Aspiration)
Merged_Target_Consonants$Gemination = droplevels(Merged_Target_Consonants$Gemination)
contrasts(Merged_Target_Consonants$Gemination)
summary(Merged_Target_Consonants$RBnD)
summary(Merged_Target_Consonants$LBnD)
summary(Merged_Target_Consonants$FreqEng)
summary(Merged_Target_Consonants$FreqHin)
summary(Merged_Target_Consonants$FreqRel)
# temp.freqrel=log10(10**(Merged_Target_Consonants$FreqEng)/10**(Merged_Target_Consonants$FreqHin))
# cor.test(Merged_Target_Consonants$FreqRel,temp.freqrel)
# summary(Merged_Target_Consonants$FreqRel-temp.freqrel)
# Manner + Place + Voicing + Aspiration +
#   Gemination + FreqEng + FreqHin + FreqRel + LBnD +
#   RBnD
# cleaning up vowel df
Merged_Target_Vowels = Merged_Target[Merged_Target$SegmentType == 'vowel',]
str(Merged_Target_Vowels)
Merged_Target_Vowels$V.Roundedness = droplevels(Merged_Target_Vowels$V.Roundedness)
contrasts(Merged_Target_Vowels$V.Roundedness)
Merged_Target_Vowels$V.Backness = droplevels(Merged_Target_Vowels$V.Backness)
contrasts(Merged_Target_Vowels$V.Backness)
Merged_Target_Vowels$V.Height = droplevels(Merged_Target_Vowels$V.Height)
contrasts(Merged_Target_Vowels$V.Height)
Merged_Target_Vowels$Length = droplevels(Merged_Target_Vowels$Length)
contrasts(Merged_Target_Vowels$Length)
Merged_Target_Vowels$V.Nas.Oral = droplevels(Merged_Target_Vowels$V.Nas.Oral)
contrasts(Merged_Target_Vowels$V.Nas.Oral)
summary(Merged_Target_Vowels$RBnD)
summary(Merged_Target_Vowels$LBnD)

Consonant_Model = lmer(Error ~ Manner + Place + Voicing + Aspiration +                         Gemination + FreqEng + LBnD +
                         RBnD +  (1|Speaker)  + 
                         (1|Word), data = Merged_Target_Consonants)
summary(Consonant_Model)
library(car)
# install.packages('car')
qqp(resid(Consonant_Model))

plot_model(Consonant_Model, type = "pred", terms = c("Manner"))

#Consonant_Model_NoSpkr = lmer(Error ~ Manner + Place + Voicing + Aspiration +
#                         Gemination + FreqEng + FreqHin + FreqRel + LBnD +
#                         RBnD + (1|Phone) + 
#                         (1|Word), data = Merged_Target_Consonants)




anova(Consonant_Model)
Vowel_Model = lmer(Error ~ V.Height + V.Backness + V.Roundedness + 
                     Length + V.Nas.Oral  + FreqEng +
                     LBnD + RBnD +  (1|Speaker) + (1|Phone) + 
                         (1|Word), data=Merged_Target_Vowels)
Vowel_Model_NoSpkr = lmer(Error ~ V.Height + V.Backness + V.Roundedness + 
                     Length + V.Nas.Oral  + FreqEng +
                     LBnD + RBnD + (1|Phone) + 
                     (1|Word), data=Merged_Target_Vowels)
