library(ggplot2)
library(gridExtra)
setwd("~/Projects_2019/codemixed_analysis/scripts")
# Experiment II A
Gold_With_CM = read.csv('../Evaluation.Dataset/Exp_2A_Gold.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_CM = read.csv('../Evaluation.Dataset/Exp_2A_CM.txt', sep = '\t', header = TRUE, na.strings="")
Eng_Phones = read.csv('../text_data/48.Eng.Phones.Distribution.txt', sep = '\t', header = TRUE, na.strings="")
Hin_Phones = read.csv('../text_data/48.Hin.Phones.Distribution.txt', sep = '\t', header = TRUE, na.strings="")
Gold_With_CM$MidPoint = (Gold_With_CM$Right + Gold_With_CM$Left)/2
Aligned_by_CM$MidPoint = (Aligned_by_CM$Right + Aligned_by_CM$Left)/2
View(Gold_With_CM)
View(Aligned_by_CM)
Error_CM = abs(Gold_With_CM$MidPoint - Aligned_by_CM$MidPoint)*1000
Error_DF = data.frame(Gold_With_CM$MidPoint, Aligned_by_CM$MidPoint, Error_CM, Gold_With_CM$Phone)
Mean_Segment_Error = aggregate(Error_DF$Error_CM, list(Gold_With_CM$Phone), mean)
colnames(Mean_Segment_Error) = c("Phone", "Error")
required_hin = Hin_Phones[Hin_Phones$Phone %in% Mean_Segment_Error$Phone,]
required_eng = Eng_Phones[Eng_Phones$Phone %in% Mean_Segment_Error$Phone,]
ToCorr_Hin = merge(Mean_Segment_Error, required_hin, by="Phone")
ToCorr_Eng = merge(Mean_Segment_Error, required_eng, by="Phone")
correlation_Error_Hin = cor.test(ToCorr_Hin$Error, log(ToCorr_Hin$Freq))
correlation_Error_Eng = cor.test(ToCorr_Eng$Error, log(ToCorr_Eng$Freq))

Error_Gold_CM = data.frame(table((Error_CM)))
Error_Gold_CM$Var1 = as.double(as.character(Error_Gold_CM$Var1))
CM_plot = ggplot(data = Error_Gold_CM, 
             aes(x = Var1,
                 y = Freq, width = 2)) +
  geom_bar(stat = "identity", fill = "steelblue", color = "blue") + 
   #scale_y_continuous() + scale_x_continuous() +
  theme(text = element_text(size=18)) +
  theme(axis.line = element_line(size = 0.4, colour = "black")) +
  #stat_function(
  #  fun = dnorm, 
  #  args = list(mean = mean(Error_Gold_CM$Var1), sd = sd(Error_Gold_CM$Var1)), 
   # ) +
  xlim(-1, 200) +
  labs(x = 'Absolute difference between midpoints (msec)', title = 'Aligned by Code-Mixed Hindi-English')
CM_plot
