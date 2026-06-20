setwd("~/Projects_2019/codemixed_analysis/scripts_II")
library(lmerTest)
library(stringr)
library("dplyr")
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

## we scaled error on the basis of speaker - why did we do this? ###
MFA_Data = ddply(MFA_Data, .(Speaker), function(x){x$scaled.Error = scale(x$Error)
return(x)})


Merged_Target = merge(MFA_Data, Phoneme_Chart, by = "Phone")
View(Merged_Target)

# cleaning up cons df
Merged_Target_Consonants = Merged_Target[Merged_Target$SegmentType == 'consonant',]
Merged_Target_Consonants$Manner = droplevels(Merged_Target_Consonants$Manner)
levels(Merged_Target_Consonants$Manner) = list("affricate" = c("affricate"), "fricative"=c("fricative"), "nasal"=c("nasal"), "approximant"=c("lateral-approximant", "approximant", "flap"), "stop"=c("stop", "affricate"))

levels(Merged_Target_Consonants$Place) = list("labial" = c("bilabial", "labiodental"), "coronal"=c("dental", "alveolar", "postalveolar", "retroflex"), "dorsal"=c("glottal", "palatal", "velar", "uvular"))

Pam_Place = aggregate(Merged_Target_Consonants$Error, list(Merged_Target_Consonants$Place), FUN=mean) 
ggplot(Pam_Place, aes(x = Group.1, y = x, fill = Group.1)) + geom_col(width = 0.5) + ylim(0, 20) + ggtitle("Place vs Error")
Pam_Manner = aggregate(Merged_Target_Consonants$Error, list(Merged_Target_Consonants$Manner), FUN=mean)
Pam_Manner_Freq = aggregate(Merged_Target_Consonants$Error, list(Merged_Target_Consonants$Manner), FUN=length)
ggplot(Pam_Manner_Freq, aes(x = Group.1, y = x, fill = Group.1)) + geom_col(width = 0.5) + ylim(0, 20) + ggtitle("Manner vs Error")

Pam_Voicing = aggregate(Merged_Target_Consonants$Error, list(Merged_Target_Consonants$Voicing), FUN=mean)
ggplot(Pam_Voicing, aes(x = Group.1, y = x, fill = Group.1)) + geom_col(width = 0.5) + ylim(0, 20) + ggtitle("Voicing vs Error")

Pam_Aspiration = aggregate(Merged_Target_Consonants$Error, list(Merged_Target_Consonants$Aspiration), FUN=mean) 
ggplot(Pam_Aspiration, aes(x = Group.1, y = x, fill = Group.1)) + geom_col(width = 0.5) + ylim(0, 20) + ggtitle("Aspiration vs Error")

Pam_Gemination = aggregate(Merged_Target_Consonants$Error, list(Merged_Target_Consonants$Gemination), FUN=mean) 

ggplot(Pam_Gemination, aes(x = Group.1, y = x, fill = Group.1)) + geom_col(width = 0.5) + ylim(0, 20) + ggtitle("Gemination vs Error")

### collapsing levels ###


Merged_Target_Consonants$Manner.ReO = factor(Merged_Target_Consonants$Manner, levels = c("fricative", "stop", "nasal", "approximant"))
Merged_Target_Consonants$Place.ReO = factor(Merged_Target_Consonants$Place, levels = c("labial", "coronal", "dorsal"))
table(Merged_Target_Consonants$Manner.ReO)
Manner.Helmert = matrix(c(3/4, -1/4, -1/4, -1/4, 0, 2/3, -1/3, -1/3, 0, 0, 1/2, -1/2), ncol = 3)
contrasts(Merged_Target_Consonants$Manner.ReO) = Manner.Helmert

Place.Helmert = matrix(c(2/3, -1/3, -1/3, 0, 1/2, -1/2), ncol = 2)
Merged_Target_Consonants$Place.ReO = droplevels(Merged_Target_Consonants$Place)
contrasts(Merged_Target_Consonants$Place.ReO) = Place.Helmert


Merged_Target_Consonants$Voicing = droplevels(Merged_Target_Consonants$Voicing)
contrasts(Merged_Target_Consonants$Voicing)

Merged_Target_Consonants$Aspiration = droplevels(Merged_Target_Consonants$Aspiration)
contrasts(Merged_Target_Consonants$Aspiration)

Merged_Target_Consonants$Gemination = droplevels(Merged_Target_Consonants$Gemination)
contrasts(Merged_Target_Consonants$Gemination)

Consonant_Model = lmer(Error ~ Manner.ReO + Place.ReO + Voicing + Aspiration +                         Gemination + FreqEng + LBnD +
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

Vowel_Model = lmer(Error ~ V.Height + V.Backness + V.Roundedness + 
                     Length + V.Nas.Oral  + FreqEng +
                     LBnD + RBnD +  (1|Speaker) + (1|Phone) + 
                         (1|Word), data=Merged_Target_Vowels)
Vowel_Model_NoSpkr = lmer(Error ~ V.Height + V.Backness + V.Roundedness + 
                     Length + V.Nas.Oral  + FreqEng +
                     LBnD + RBnD + (1|Phone) + 
                     (1|Word), data=Merged_Target_Vowels)
