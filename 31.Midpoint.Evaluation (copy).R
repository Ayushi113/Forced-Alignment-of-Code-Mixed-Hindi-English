library(ggplot2)
library(gridExtra)
setwd("~/Projects_2019/codemixed_analysis/scripts")
# Experiment II A
Gold_With_CM = read.csv('../Evaluation.Dataset/Gold_Aligned_Info_Full.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_CM = read.csv('../Evaluation.Dataset/CM_Aligned_Info_Full.txt', sep = '\t', header = TRUE, na.strings="")
Gold_With_CM$MidPoint = (Gold_With_CM$Right + Gold_With_CM$Left)/2
Aligned_by_CM$MidPoint = (Aligned_by_CM$Right + Aligned_by_CM$Left)/2
View(Gold_With_CM)
View(Aligned_by_CM)
Error_CM = abs(Gold_With_CM$MidPoint - Aligned_by_CM$MidPoint)*1000
Error_CM = sapply(Error_CM, FUN=function(x) ifelse(x==0, 0.1,x))

Error_Gold_CM = data.frame(table((Error_CM)))
Error_Gold_CM$Var1 = as.double(Error_Gold_CM$Var1)
CM_plot = ggplot(data = Error_Gold_CM, 
             aes(x = Var1,
                 y = Freq, width = 1)) +
  geom_bar(stat = "identity", fill = "steelblue", color = 'black') + theme_minimal() + 
  xlim(0, 100) + ylim(0, 800) +
  #theme(text = element_text(size=29)) +
  theme(axis.line = element_line(size = 0.4, colour = "black")) +
  labs(x = 'Absolute difference between midpoints (msec)', title = 'Aligned by Code-Mixed Hindi-English')
CM_plot

# Experiment II B
Gold_With_ENG = read.csv('../Evaluation.Dataset/Gold_WEng_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_ENG = read.csv('../Evaluation.Dataset/Eng_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Gold_With_ENG$MidPoint = (Gold_With_ENG$Right + Gold_With_ENG$Left)/2
Aligned_by_ENG$MidPoint = (Aligned_by_ENG$Right + Aligned_by_ENG$Left)/2
Error_ENG = abs(Gold_With_ENG$MidPoint - Aligned_by_ENG$MidPoint)*1000
Error_ENG = sapply(Error, FUN=function(x) ifelse(x==0, 0.1,x))

Error_Gold_ENG = data.frame(table((Error_ENGs)))
Error_Gold_ENG$Var1 = as.double(Error_Gold_ENG$Var1)
ENG_plot = ggplot(data = Error_Gold_ENG, 
             aes(x = Var1,
                 y = Freq, width = 1)) +
  geom_bar(stat = "identity", fill = "steelblue", color = 'black') + theme_minimal() + 
  xlim(0, 100) + ylim(0, 800) +
  #theme(text = element_text(size=29)) +
  theme(axis.line = element_line(size = 0.4, colour = "black")) +
  labs(x = 'Absolute difference between midpoints (msec)', title = 'Aligned by Monolingual English')
ENG_plot

# Experiment II C
Gold_With_HIN = read.csv('../Evaluation.Dataset/Gold_WHin_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Aligned_by_HIN = read.csv('../Evaluation.Dataset/Hin_Aligned_Info.txt', sep = '\t', header = TRUE, na.strings="")
Gold_With_HIN$MidPoint = (Gold_With_HIN$Right + Gold_With_HIN$Left)/2
Aligned_by_HIN$MidPoint = (Aligned_by_HIN$Right + Aligned_by_HIN$Left)/2
Error_Hin = abs(Gold_With_ENG$MidPoint - Aligned_by_HIN$MidPoint)*1000
Error_Hin = sapply(Error, FUN=function(x) ifelse(x==0, 0.1,x))

Error_Gold_HIN = data.frame(table((Error_Hin)))
Error_Gold_HIN$Var1 = as.double(Error_Gold_HIN$Var1)
HIN_plot = ggplot(data = Error_Gold_HIN, 
             aes(x = Var1,
                 y = Freq, width = 1)) +
  geom_bar(stat = "identity", fill = "steelblue", color = 'black') + theme_minimal() + 
  xlim(0, 100) + ylim(0, 800) +
  #theme(text = element_text(size=29)) +
  theme(axis.line = element_line(size = 0.4, colour = "black")) +
  labs(x = 'Absolute difference between midpoints (msec)', title = 'Aligned by Monolingual Hindi')

Gold_ENG
Error_G = Error_Gold_CM[Error_Gold_CM < 5]

length(Error_G)
Error_G = Error_Gold_CM[Error_Gold_CM < 10]
length(Error_G)
Error_G = Error_Gold_CM[Error_Gold_CM < 5]
length(Error_G)
length(Error_Gold_CM)