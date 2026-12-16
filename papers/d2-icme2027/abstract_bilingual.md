# Bilingual abstract: Through Human Eyes and Ears (v6)

The English abstract is the one in `main.tex` (132 words; ICME 2027 asks for about 100-150 and requires the CMT form to match the PDF).
The zh-TW abstract is written independently, not translated word for word, and covers the same points in the same order.

## English (132 words)

Omni-modal models are increasingly used to judge emotion from voice and face, but where do their judgements depart from people's? We compare four open omni-modal models with human vote distributions collected separately for voice-only, face-only and audio-visual presentations of the same clips, on acted (CREMA-D, RAVDESS) and conversational (EmotionTalk) speech. Decomposing the audio-visual gap in a single unit shows that, even after calibration, how each cue is judged on its own accounts for at least 85% of the gap, mostly through the face, while combination adds at most 0.08 bits per vote and, on CREMA-D, follows people's rule even under conflicting cues. Linear probes recover the missing information from the model's final layer, and fine-tuning on single-cue clips alone improves audio-visual judgements, unlike a shuffled-label control. The bottleneck is perception, not fusion.

**Keywords:** multimodal emotion recognition; omni-modal language models; human label variation; cue combination; audio-visual perception

## 繁體中文（約 330 字）

全模態（omni-modal）模型愈來愈常被用來從聲音與臉部判斷情緒，但它們的判斷究竟在哪個環節偏離人類？本研究以四個開源全模態模型為對象，將其輸出與人類投票分布比較；同一批影片分別由不同評分者在僅聽聲音、僅看臉部、音視覺並用三種條件下評分，資料涵蓋表演式語料（CREMA-D、RAVDESS）與對話語料（EmotionTalk）。我們以同一單位把音視覺條件下的落差拆成「單一線索判斷」與「線索整合」兩部分。結果顯示，即使先校準模型的過度自信，單一線索的判斷仍佔落差的至少 85%，且主要來自臉部；整合造成的落差每票至多 0.08 位元，在 CREMA-D 上甚至當聲音與臉部相互矛盾時，模型的整合方式仍與預測人類音視覺投票的規則一致。線性探測可從模型最後一層讀出缺少的資訊，顯示問題出在模型如何讀出其內部表徵；僅以單一線索影片微調（編碼器凍結），即可改善從未訓練過的音視覺判斷，而標籤打亂的對照組則無此效果。因此，類人的音視覺情緒判斷，其瓶頸在感知，而非融合。

**關鍵詞：** 多模態情緒辨識；全模態語言模型；人類標籤變異；線索整合；音視覺感知
