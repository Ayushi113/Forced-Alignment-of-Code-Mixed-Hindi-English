library(ggplot2)
library(gridExtra)
setwd("~/Projects_2019/codemixed_analysis/scripts")
# Experiment II A
Gold_With_Hin = read.csv('../Evaluation.Dataset/Exp_2B_Gold.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_Hin = read.csv('../Evaluation.Dataset/Exp_2B_Hin.txt', sep = '\t', header = TRUE, na.strings="")
Eng_Phones = read.csv('../text_data/48.Eng.Phones.Distribution.txt', sep = '\t', header = TRUE, na.strings="")
Hin_Phones = read.csv('../text_data/48.Hin.Phones.Distribution.txt', sep = '\t', header = TRUE, na.strings="")
Gold_With_Hin$MidPoint = (Gold_With_Hin$Right + Gold_With_Hin$Left)/2
Aligned_by_Hin$MidPoint = (Aligned_by_Hin$Right + Aligned_by_Hin$Left)/2

Error_Hin = abs(Gold_With_Hin$MidPoint - Aligned_by_Hin$MidPoint)*1000
Error_DF = data.frame(Gold_With_Hin$MidPoint, Aligned_by_Hin$MidPoint, Error_Hin, Gold_With_Hin$Phone)
Mean_Segment_Error = aggregate(Error_DF$Error_Hin, list(Gold_With_Hin$Phone), mean)
colnames(Mean_Segment_Error) = c("Phone", "Error")
required_hin = Hin_Phones[Hin_Phones$Phone %in% Mean_Segment_Error$Phone,]
required_eng = Eng_Phones[Eng_Phones$Phone %in% Mean_Segment_Error$Phone,]
ToCorr_Hin = merge(Mean_Segment_Error, required_hin, by="Phone")
ToCorr_Eng = merge(Mean_Segment_Error, required_eng, by="Phone")
correlation_Error_Hin = cor.test(ToCorr_Hin$Error, log(ToCorr_Hin$Freq))
correlation_Error_Eng = cor.test(ToCorr_Eng$Error, log(ToCorr_Eng$Freq))


Error_Gold_HIN = data.frame(table((Error_Hin)))
Error_Gold_HIN$Var1 = as.double(as.character(Error_Gold_HIN$Var1))
HIN_plot = ggplot(data = Error_Gold_HIN, 
                  aes(x = Var1,
                      y = Freq, width = 2)) +
  geom_bar(stat = "identity", fill = "steelblue", color = 'blue')  + 
  xlim(-1, 200) + ylim(0, 1000) +
  theme(text = element_text(size=18)) +
  theme(axis.line = element_line(size = 0.4, colour = "black")) +
  labs(x = 'Absolute difference between midpoints (msec)', title = 'Aligned by Monolingual Hindi')
HIN_plot
