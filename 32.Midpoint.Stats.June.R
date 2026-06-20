library(ggplot2)
library(gridExtra)
setwd("~/Projects_2019/codemixed_analysis/scripts")
# Code-mixed Words:
Gold_With_CMW = read.csv('../Evaluation.June/Gold-w-CoM-W_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_CMW = read.csv('../Evaluation.June/CoM-W_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")

Gold_With_CMW$MidPoint = (Gold_With_CMW$Right + Gold_With_CMW$Left)/2
Aligned_by_CMW$MidPoint = (Aligned_by_CMW$Right + Aligned_by_CMW$Left)/2
Error_CMW = abs(Gold_With_CMW$MidPoint - Aligned_by_CMW$MidPoint)*1000
CMW_Phone_Error = data.frame(Gold_With_CMW$Phone, Error_CMW)
Tolerance_CMW = 
  nrow(CMW_Phone_Error[CMW_Phone_Error$Error_CMW <= 5,])/nrow(CMW_Phone_Error)*100
summary(CMW_Phone_Error)

# Code-Mixed Sentences:
Gold_With_CMS = read.csv('../Evaluation.June/Gold-w-CoM-S_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_CMS = read.csv('../Evaluation.June/CoM-S_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")

Gold_With_CMS$MidPoint = (Gold_With_CMS$Right + Gold_With_CMS$Left)/2
Aligned_by_CMS$MidPoint = (Aligned_by_CMS$Right + Aligned_by_CMS$Left)/2
Error_CMS = abs(Gold_With_CMS$MidPoint - Aligned_by_CMS$MidPoint)*1000
CMS_Phone_Error = data.frame(Gold_With_CMS$Phone, Error_CMS)
Tolerance_CMS = 
  nrow(CMS_Phone_Error[CMS_Phone_Error$Error_CMS <= 5,])/nrow(CMS_Phone_Error)*100

summary(CMS_Phone_Error)

# Hindi Phrases:
Gold_With_HinP = read.csv('../Evaluation.June/Gold-w-HIN-P_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_HinP = read.csv('../Evaluation.June/HIN-P_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")

Gold_With_HinP$MidPoint = (Gold_With_HinP$Right + Gold_With_HinP$Left)/2
Aligned_by_HinP$MidPoint = (Aligned_by_HinP$Right + Aligned_by_HinP$Left)/2
Error_HinP = abs(Gold_With_HinP$MidPoint - Aligned_by_HinP$MidPoint)*1000
HinP_Phone_Error = data.frame(Gold_With_HinP$Phone, Error_HinP)
Tolerance_HinP = 
  nrow(HinP_Phone_Error[HinP_Phone_Error$Error_HinP <= 5,])/nrow(HinP_Phone_Error)*100

summary(HinP_Phone_Error)

# Hindi Words:
Gold_With_HinW = read.csv('../Evaluation.June/Gold-w-HIN-W_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_HinW = read.csv('../Evaluation.June/HIN-W_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")

Gold_With_HinW$MidPoint = (Gold_With_HinW$Right + Gold_With_HinW$Left)/2
Aligned_by_HinW$MidPoint = (Aligned_by_HinW$Right + Aligned_by_HinW$Left)/2
Error_HinW = abs(Gold_With_HinW$MidPoint - Aligned_by_HinW$MidPoint)*1000
HinW_Phone_Error = data.frame(Gold_With_HinW$Phone, Error_HinW)
Tolerance_HinW = 
  nrow(HinW_Phone_Error[HinW_Phone_Error$Error_HinW <= 5,])/nrow(HinW_Phone_Error)*100

summary(HinW_Phone_Error)


Diff_Error_2B_2C = B2_Phone_Error$Error_Hin - C2_Phone_Error$Error_Eng
plot(B2_Phone_Error$Error_Hin,C2_Phone_Error$Error_Eng)
plot(Diff_Error_2B_2C)
Diff_Zscore = (Diff_Error_2B_2C-mean(Diff_Error_2B_2C))/sd(Diff_Error_2B_2C)

plot(density(Diff_Zscore))

Phone_Diff_ZScore = data.frame(Gold_With_Eng$Phone, Diff_Error_2B_2C, Diff_Zscore)
colnames(Phone_Diff_ZScore) = c('Phone', 'Diff_Error_2B_2C', 'Diff_Zscore')

Those_Above = Phone_Diff_ZScore[Phone_Diff_ZScore$Diff_Zscore >= 1,]
Those_Below = Phone_Diff_ZScore[Phone_Diff_ZScore$Diff_Zscore <= -1,]

length(Those_Above$Phone)
length(Those_Below$Phone)
Percent_Above = table(droplevels(Those_Above$Phone))
All_Phones = table(droplevels(Phone_Diff_ZScore$Phone))
Percent_Above = data.frame(Percent_Above)
All_Phones = data.frame(All_Phones)
View(All_Phones)
Merged_Phones_Above = merge(Percent_Above, All_Phones, by="Var1")
Merged_Phones_Above$Percent = Merged_Phones_Above$Freq.x/Merged_Phones_Above$Freq.y

Diff_Abs_Means = data.frame(aggregate(Those_Above$Diff_Error_2B_2C~Those_Above$Phone, list(Those_Above$Phone), mean))
Merged_Phones_Above = merge(Merged_Phones_Above, Diff_Abs_Means, by="Var1")


Percent_Below = table(droplevels(Those_Below$Phone))
All_Phones = table(droplevels(Phone_Diff_ZScore$Phone))
Percent_Below = data.frame(Percent_Below)
All_Phones = data.frame(All_Phones)
View(All_Phones)
Merged_Phones_Below = merge(Percent_Below, All_Phones, by="Var1")
Merged_Phones_Below$Perc7ent = Merged_Phones_Below$Freq.x/Merged_Phones_Below$Freq.y
View(Merged_Phones_Below)
Diff_Abs_Means_Below = data.frame(aggregate(Those_Below$Diff_Error_2B_2C~Those_Below$Phone, list(Those_Below$Phone), mean))
colnames(Diff_Abs_Means_Below) = c("Var1", "Mean_Diff")

Merged_Phones_Below = merge(Merged_Phones_Below, Diff_Abs_Means_Below, by="Var1")



sort(round(Percent_Above/sum()*100,2))

Percent_Below = table(droplevels(Those_Below$Phone))
sort(round(Percent_Below/sum(Percent_Below)*100,2))
