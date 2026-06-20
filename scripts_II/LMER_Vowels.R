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
Gold_Data = read.csv('../text_data_II/Info_Files_WordTrain/Embedded/HIN-W_Gold_Embedded.txt', sep = '\t', header = TRUE, na.strings="")
MFA_Data = read.csv('../text_data_II/Info_Files_WordTrain/Embedded/HIN-W_MFA_Embedded.txt', sep = '\t', header = TRUE, na.strings="")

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
summary(Merged_Target_Consonants$Manner)
levels(Merged_Target_Consonants$Manner) = list("affricate" = c("affricate"), "fricative"=c("fricative"), "nasal"=c("nasal"), "approximant"=c("lateral-approximant", "approximant", "flap"), "stop"=c("stop"))
summary(Merged_Target_Consonants$Manner)

levels(Merged_Target_Consonants$Place) = list("labial" = c("bilabial", "labiodental"), "coronal"=c("dental", "alveolar", "postalveolar", "retroflex"), "dorsal"=c("palatal", "velar", "uvular"), "post-dorsal"=c("glottal"))
Manner.Desired.Order = c("approximant", "nasal", "fricative", "affricate", "stop") # sonority scale
Manner.Desired.Rev.Order = c("stop", "affricate", "fricative", "nasal", "approximant") # reversed sonority scale = opposite direction

### reordering based on sonority and reverse ###
Merged_Target_Consonants$Manner.Sonority = factor(Merged_Target_Consonants$Manner, levels = Manner.Desired.Order)
Merged_Target_Consonants$Manner.Reverse.Sonority = factor(Merged_Target_Consonants$Manner, levels = Manner.Desired.Rev.Order)
### checking if levels are correct ###
levels(Merged_Target_Consonants$Manner.Sonority)
levels(Merged_Target_Consonants$Manner.Reverse.Sonority)


### creating a Helmert table ####
Manner.Helmert = matrix(c(4/5, -1/5, -1/5, -1/5, -1/5, 0, 3/4, -1/4, -1/4, -1/4, 0, 0, 2/3, -1/3, -1/3, 0, 0, 0, 1/2, -1/2), ncol = 4) 
### setting colnames and contrasts for Sonority #### 
colnames(Manner.Helmert) = c("approximant", "nasal", "fricative", "affricate")
contrasts(Merged_Target_Consonants$Manner.Sonority) = Manner.Helmert
contrasts(Merged_Target_Consonants$Manner.Sonority)
### setting colnames and contrasts for Reverse sonority ####
colnames(Manner.Helmert) = c("stop", "affricate", "fricative", "nasal")
contrasts(Merged_Target_Consonants$Manner.Reverse.Sonority) = Manner.Helmert
contrasts(Merged_Target_Consonants$Manner.Reverse.Sonority)

#########re-ordering based on Place; coronal as reference level######
### each level compared against coronal ####
Merged_Target_Consonants$Place.ReO = factor(Merged_Target_Consonants$Place, levels = c("dorsal", "post-dorsal", "labial", "coronal"))
levels(Merged_Target_Consonants$Place.ReO)
#### creating a code-scheme with coronal as ref level ###
Place.Code.Scheme = matrix(c(1/2, 0, 0, -1/2, 0, 1/2, 0, -1/2, 0, 0, 1/2, -1/2), ncol = 3)
colnames(Place.Code.Scheme) = c("dorsal", "post-dorsal", "labial")
contrasts(Merged_Target_Consonants$Place.ReO) = Place.Code.Scheme
contrasts(Merged_Target_Consonants$Place.ReO)
#########re-ordering based on Aspiration; unaspirated as reference level######
## unvoiced influence > voiced
## https://asa.scitation.org/doi/pdf/10.1121/1.385345
Merged_Target_Consonants$Voicing = droplevels(Merged_Target_Consonants$Voicing)
Merged_Target_Consonants$Voice.ReO = factor(Merged_Target_Consonants$Voicing, levels = c("voiced", "unvoiced"))
levels(Merged_Target_Consonants$Voice.ReO)
Voicing.Code.Scheme = matrix(c(1/2, -1/2), ncol = 1)
colnames(Voicing.Code.Scheme) = c("voiced")
contrasts(Merged_Target_Consonants$Voice.ReO) = Voicing.Code.Scheme

#########re-ordering based on Aspiration; aspirated as reference level######
## aspirated influence > unaspirated
## https://link.springer.com/article/10.1007/s12652-020-01703-x
Merged_Target_Consonants$Aspiration = droplevels(Merged_Target_Consonants$Aspiration)
Merged_Target_Consonants$Aspiration.ReO = factor(Merged_Target_Consonants$Aspiration, levels = c("unaspirated", "aspirated"))
levels(Merged_Target_Consonants$Aspiration.ReO)
contrasts(Merged_Target_Consonants$Aspiration.ReO)
Aspiration.Code.Scheme = matrix(c(1/2, -1/2), ncol = 1)
colnames(Aspiration.Code.Scheme) = c("unaspirated")
contrasts(Merged_Target_Consonants$Aspiration.ReO) = Aspiration.Code.Scheme

#########re-ordering based on Gemination; singleton as reference level######
## singleton influence > geminate
Merged_Target_Consonants$Gemination = droplevels(Merged_Target_Consonants$Gemination)
Merged_Target_Consonants$Gemination.ReO = factor(Merged_Target_Consonants$Gemination, levels = c("geminate", "singleton"))
Geminate.Code.Scheme = matrix(c(1/2, -1/2), ncol = 1)
colnames(Geminate.Code.Scheme) = c("geminate")
contrasts(Merged_Target_Consonants$Gemination.ReO) = Geminate.Code.Scheme

### direction is reversed. less error prone is reference ##
Merged_Target_Consonants$LBnD.ReO = factor(Merged_Target_Consonants$LBnD, levels = c("C_", "V_", "#_"))
LBnD.Code.Scheme = matrix(c(1/2, 0, -1/2, 0, 1/2, -1/2), ncol = 2)
colnames(LBnD.Code.Scheme) = c("consonant", "vowel")
contrasts(Merged_Target_Consonants$LBnD.ReO) = LBnD.Code.Scheme

Merged_Target_Consonants$RBnD.ReO = factor(Merged_Target_Consonants$RBnD, levels = c("_C", "_V", "_#"))
RBnD.Code.Scheme = matrix(c(1/2, 0, -1/2, 0, 1/2, -1/2), ncol = 2)
colnames(RBnD.Code.Scheme) = c("consonant", "vowel")
contrasts(Merged_Target_Consonants$RBnD.ReO) = RBnD.Code.Scheme

Consonant_Model = lmer(Error ~ Manner.Sonority  + Place.ReO + Voice.ReO + Aspiration.ReO +  Gemination.ReO + FreqEng + LBnD.ReO + RBnD.ReO +  (1|Speaker) + (1|Word), data = Merged_Target_Consonants)
Consonant_Model2 = lmer(Error ~ Manner.Reverse.Sonority + Place.ReO + Voice.ReO + Aspiration.ReO +  Gemination.ReO + FreqEng + LBnD.ReO + RBnD.ReO +  (1|Speaker) + (1|Word), data = Merged_Target_Consonants)

summary(Consonant_Model)
summary(Consonant_Model2)
library(sjPlot) 
plot_model(model, type = "pred", terms = c("VAR")) 