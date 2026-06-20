setwd("~/Projects_2019/codemixed_analysis/scripts_II")
library(stringr)
library("dplyr")
#library(lme4)
library(lmerTest)
library(ggplot2)

Phoneme_Chart = read.csv('../text_data_II/Phoneme.Chart.PG.txt', sep = '\t', header = TRUE, na.strings="")

# Code-mixed Sentences:
Gold_Data = read.csv('../text_data_II/Info_Files/Gold-w-HIN-W_Embedded_Info.txt', sep = '\t', header = TRUE, na.strings="")
MFA_Data = read.csv('../text_data_II/Info_Files/Embedded_HIN-W_Info.txt', sep = '\t', header = TRUE, na.strings="")

Gold_Data$MidPoint = (Gold_Data$Right + Gold_Data$Left)/2
MFA_Data$MidPoint = (MFA_Data$Right + MFA_Data$Left)/2
MFA_Data$Error = abs(Gold_Data$MidPoint - MFA_Data$MidPoint)*1000
#1. What is the percentage tolerance?
Tolerance = 
  nrow(MFA_Data[MFA_Data$Error <= 50,])/length(MFA_Data$Error)*100
Tolerance
