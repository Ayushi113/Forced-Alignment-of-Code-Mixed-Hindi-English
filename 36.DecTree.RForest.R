setwd("~/Projects_2019/codemixed_analysis/scripts_II")

library(lmerTest)
library(ggplot2)
library(party)
library(xlsx)
library(partykit)
library(data.table)
library(dplyr)
library(forcats)
library(plyr)

Phoneme_Chart = read.csv('../text_data_II/Phoneme.Chart.PG.txt', sep = '\t', header = TRUE, na.strings="")
# Code-mixed Sentences:
Gold_Data = read.csv('../text_data_II/Info_Files_WordTrain/Isolated/ENG-W_Gold_Isolated.txt', sep = '\t', header = TRUE, na.strings="")
MFA_Data = read.csv('../text_data_II/Info_Files_WordTrain/Isolated/ENG-W_MFA_Isolated.txt', sep = '\t', header = TRUE, na.strings="")

Gold_Data$MidPoint = (Gold_Data$Right + Gold_Data$Left)/2
MFA_Data$MidPoint = (MFA_Data$Right + MFA_Data$Left)/2
MFA_Data$Error = abs(Gold_Data$MidPoint - MFA_Data$MidPoint)*1000
MFA_Data$Speaker = substr(MFA_Data$TextGrid, 0, 5)
MFA_Data = ddply(MFA_Data, .(Speaker), function(x){x$scaled.Error = scale(x$Error)
return(x)})
summary(MFA_Data$Speaker)
length(unique(MFA_Data$Speaker))
str(MFA_Data)
MFA_Data$scaled.Error= as.numeric(MFA_Data$scaled.Error)
summary(MFA_Data$scaled.Error)
Merged_Target = merge(MFA_Data, Phoneme_Chart, by = "Phone")
# View(Merged_Target)
str(Merged_Target)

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

summary(Merged_Target_Vowels$FreqEng)
summary(Merged_Target_Vowels$FreqHin)
summary(Merged_Target_Vowels$FreqRel)

# temp.freqrel=log10(10**(Merged_Target_Vowels$FreqEng)/10**(Merged_Target_Vowels$FreqHin))
# cor.test(Merged_Target_Vowels$FreqRel,temp.freqrel)
# summary(Merged_Target_Vowels$FreqRel-temp.freqrel)
#View(MFA_Data)
## FOR CoM-W ONLY ##
consonant_forest = cforest(scaled.Error ~  Manner + Place + Voicing + Aspiration +
                           Gemination + FreqEng + FreqHin + FreqRel + LBnD +
                             RBnD, data=Merged_Target_Consonants)
vowel_forest = cforest(scaled.Error ~  V.Height + V.Backness + V.Roundedness + 
                         Length + V.Nas.Oral  + FreqEng + FreqHin + FreqRel +
                         LBnD + RBnD, data=Merged_Target_Vowels)

## FOR HIN-W ONLY ##
consonant_forest = cforest(Error ~  Manner + Place + Voicing + Aspiration +
                             Gemination + FreqHin + LBnD +
                             RBnD, data=Merged_Target_Consonants)
vowel_forest = cforest(Error ~  V.Height + V.Backness + V.Roundedness + 
                         Length + V.Nas.Oral  + FreqHin  +
                         LBnD + RBnD, data=Merged_Target_Vowels)

## FOR ENG-W ONLY ##
consonant_forest = cforest(scaled.Error ~  Manner + Place + Voicing + Aspiration +
                             Gemination + FreqEng + LBnD +
                             RBnD, data=Merged_Target_Consonants)
vowel_forest = cforest(scaled.Error ~  V.Height + V.Backness + V.Roundedness + 
                         Length + V.Nas.Oral  + FreqEng  +
                         LBnD + RBnD, data=Merged_Target_Vowels)
summary(vowel_forest)

detach("package:plyr",unload=TRUE)

# vowel_forest
consonant_forest_varimp = varimp(consonant_forest, conditional = FALSE)
vowel_forest_varimp = varimp(vowel_forest, conditional = FALSE)


#consonant_forest_varimp = varimp(consonant_forest, conditional = TRUE)
### Plot Consonant Forest ####
consonant_forest_varimp = consonant_forest_varimp %>% 
  as.data.frame %>% 
  rename(varimp = ".") %>% 
  mutate(pred = rownames(.) %>% factor)


ggplot(consonant_forest_varimp, aes(fct_reorder(pred, varimp), varimp)) +
  geom_point() +
  labs(x = "", y = "Permutation predictor importance\n(mean decrease in AUC)") +
  geom_hline(yintercept = 0, color = "blue") +
  ggtitle("ENG-W on Isolated words (consonants)") +
  coord_flip()


### Plot Vowel Forest ####
library(dplyr)
vowel_forest_varimp = vowel_forest_varimp %>% 
  as.data.frame %>% 
  rename(varimp = ".") %>%
  mutate(pred = rownames(.) %>% factor)

ggplot(vowel_forest_varimp, aes(fct_reorder(pred, varimp), varimp)) +
  geom_point() +
  labs(x = "", y = "Permutation predictor importance\n(mean decrease in AUC)") +
  geom_hline(yintercept = 0, color = "red") +
  ggtitle("ENG-W on Isolated words (vowels)") +
  coord_flip()


