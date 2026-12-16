# Accuracy = agreement with a random rater

dataset           CREMA-D               EmotionTalk               RAVDESS              
mode                    A     AV      V           A     AV      V       A     AV      V
model                                                                                  
Baichuan-Omni-1.5   0.431  0.422  0.453       0.500  0.551  0.530   0.189  0.306  0.358
MiniCPM-o 2.6       0.456  0.274  0.272       0.593  0.489  0.438   0.256  0.210  0.207
MiniCPM-o 4.5       0.449  0.416  0.379       0.535  0.601  0.539   0.258  0.349  0.327
Qwen2.5-Omni        0.458  0.426  0.461       0.554  0.578  0.506   0.351  0.383  0.376

Base rates and human reference:
                   base  human
dataset     mode              
CREMA-D     A     0.439  0.559
            AV    0.262  0.676
            V     0.262  0.645
EmotionTalk A     0.486  0.903
            AV    0.413  0.905
            V     0.410  0.871
RAVDESS     A     0.176  0.616
            AV    0.149  0.786
            V     0.171  0.727
