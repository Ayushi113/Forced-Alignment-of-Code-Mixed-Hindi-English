setwd("~/Projects_2019/codemixed_analysis/scripts_II")
library(stringr)
library("dplyr")
#library(lme4)
library(lmerTest)
library(ggplot2)

Phoneme_Chart = read.csv('../text_data_II/Phoneme.Chart.PG.txt', sep = '\t', header = TRUE, na.strings="")

# Code-mixed Sentences:
Gold_Data = read.csv('../text_data_II/Info_Files/Gold-w-ENG-W_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
MFA_Data = read.csv('../text_data_II/Info_Files/Aligned_ENG-W_Info.txt', sep = '\t', header = TRUE, na.strings="")

Gold_Data$MidPoint = (Gold_Data$Right + Gold_Data$Left)/2
MFA_Data$MidPoint = (MFA_Data$Right + MFA_Data$Left)/2
MFA_Data$Error = abs(Gold_Data$MidPoint - MFA_Data$MidPoint)*1000
#1. What is the percentage tolerance?
Tolerance = 
  nrow(MFA_Data[MFA_Data$Error <= 50,])/length(MFA_Data$Error)*100
Tolerance
#2. What is the contribution of each phone in error?
per_phone_error  = aggregate(MFA_Data$Error, by=list(MFA_Data$Phone),
                    FUN=mean, na.rm=TRUE)
per_phone_error = per_phone_error[order(per_phone_error$x),]
colnames(per_phone_error) = c('Phone', 'Error')
write.table(per_phone_error, '../text_data_II/CoM-S.PerPhone.Error.txt', row.names = FALSE, sep = '\t' )
Merged_Target = merge(MFA_Data, Phoneme_Chart, by = "Phone")
View(Merged_Target)
Merged_Target_Consonants = Merged_Target[Merged_Target$SegmentType == 'consonant',]
Merged_Target_Vowels = Merged_Target[Merged_Target$SegmentType == 'vowel',]

By_SegmentType = lmer(Error ~ SegmentType +  (1|Word) + (1|TextGrid),   
                      data = Merged_Target, REML = FALSE)

By_V.Height = lmer(Error ~ V.Height +  (1|Word) + (1|TextGrid),   
                      data = Merged_Target_Vowels, REML = FALSE)
By_V.Backness = lmer(Error ~ V.Backness +  (1|Word) + (1|TextGrid),   
                      data = Merged_Target_Vowels, REML = FALSE)
By_V.Roundedness = lmer(Error ~ V.Roundedness +  (1|Word) + (1|TextGrid),   
                     data = Merged_Target_Vowels, REML = FALSE)
By_V.Nasal = lmer(Error ~ V.Nas.Oral +  (1|Word) + (1|TextGrid),   
                        data = Merged_Target_Vowels, REML = FALSE)

By_C.Manner = lmer(Error ~  Manner +  (1|Word) + (1|TextGrid),   
                   data = Merged_Target_Consonants, REML = FALSE)
By_C.Place = lmer(Error ~  Place +  (1|Word) + (1|TextGrid),   
                     data = Merged_Target_Consonants, REML = FALSE)
By_C.Voicing = lmer(Error ~  Voicing +  (1|Word) + (1|TextGrid),   
                        data = Merged_Target_Consonants, REML = FALSE)
By_C.Aspiration = lmer(Error ~  Aspiration +  (1|Word) + (1|TextGrid),   
                  data = Merged_Target_Consonants, REML = FALSE)
By_C.Gemination = lmer(Error ~  Gemination +  (1|Word) + (1|TextGrid),   
                       data = Merged_Target_Consonants, REML = FALSE)


Merged_Preceding = merge(Merged_Target, Phoneme_Chart, by = "Pre", sort = F)
View(Merged_DF_CMS)
