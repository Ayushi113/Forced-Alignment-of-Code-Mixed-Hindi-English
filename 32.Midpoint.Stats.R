library(ggplot2)
library(gridExtra)
setwd("~/Projects_2019/codemixed_analysis/scripts")
# Experiment II A
Gold_With_CM = read.csv('../Evaluation.Dataset/Exp_2A_Gold.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_CM = read.csv('../Evaluation.Dataset/Exp_2A_CM.txt', sep = '\t', header = TRUE, na.strings="")

Gold_With_CM$MidPoint = (Gold_With_CM$Right + Gold_With_CM$Left)/2
Aligned_by_CM$MidPoint = (Aligned_by_CM$Right + Aligned_by_CM$Left)/2
Error_CM = abs(Gold_With_CM$MidPoint - Aligned_by_CM$MidPoint)*1000
A2_Phone_Error = data.frame(Gold_With_CM$Phone, Error_CM)

# Experiment II B
Gold_With_Hin = read.csv('../Evaluation.Dataset/Exp_2B_Gold.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_Hin = read.csv('../Evaluation.Dataset/Exp_2B_Hin.txt', sep = '\t', header = TRUE, na.strings="")
Gold_With_Hin$MidPoint = (Gold_With_Hin$Right + Gold_With_Hin$Left)/2
Aligned_by_Hin$MidPoint = (Aligned_by_Hin$Right + Aligned_by_Hin$Left)/2
Error_Hin = abs(Gold_With_Hin$MidPoint - Aligned_by_Hin$MidPoint)*1000
B2_Phone_Error = data.frame(Gold_With_Hin$Phone, Error_Hin)
# Experiment II C
Gold_With_Eng = read.csv('../Evaluation.Dataset/Exp_2C_Gold.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_Eng = read.csv('../Evaluation.Dataset/Exp_2C_Eng.txt', sep = '\t', header = TRUE, na.strings="")
Gold_With_Eng$MidPoint = (Gold_With_Eng$Right + Gold_With_Eng$Left)/2
Aligned_by_Eng$MidPoint = (Aligned_by_Eng$Right + Aligned_by_Eng$Left)/2
Error_Eng = abs(Gold_With_Eng$MidPoint - Aligned_by_Eng$MidPoint)*1000
C2_Phone_Error = data.frame(Gold_With_Eng$Phone, Error_Eng)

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
Merged_Phones_Below$Percent = Merged_Phones_Below$Freq.x/Merged_Phones_Below$Freq.y
View(Merged_Phones_Below)
Diff_Abs_Means_Below = data.frame(aggregate(Those_Below$Diff_Error_2B_2C~Those_Below$Phone, list(Those_Below$Phone), mean))
colnames(Diff_Abs_Means_Below) = c("Var1", "Mean_Diff")

Merged_Phones_Below = merge(Merged_Phones_Below, Diff_Abs_Means_Below, by="Var1")



sort(round(Percent_Above/sum()*100,2))

Percent_Below = table(droplevels(Those_Below$Phone))
sort(round(Percent_Below/sum(Percent_Below)*100,2))
