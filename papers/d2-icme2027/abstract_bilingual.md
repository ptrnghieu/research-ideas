# Bilingual abstract: Through Human Eyes and Ears (v16.8)

The English abstract is the one in `main.tex` (149 words; ICME 2027 asks for about 100-150 and requires the CMT form to match the PDF).
Paste it into CMT exactly as below. The zh-TW abstract covers the same points in the same order.

**Title (CMT):** Through Human Eyes and Ears: Diagnosing Audio-Visual Emotion Judgement in Open Omni-Modal Models

## English (149 words)

Omni-modal models judge emotion from voice and face, but where do their judgements part from people's? We compare four open 7–8B omni-modal models with human vote distributions collected separately for voice-only, face-only and audio-visual presentations of the same clips, on two datasets. Measured in bits per human vote, the gap to people on audio-visual clips splits into a single-cue gap, arising from how each cue is judged on its own, and a combination gap, arising from how the two judgements are fused. The single-cue gap accounts for most of the total (69–100% under three pooling rules), mostly through the face, where people find most information. In a controlled fine-tuning test, training on human votes repairs mainly this single-cue judgement, whether the clips are single-cue or audio-visual. For these models, human-like audio-visual emotion judgement is limited mainly by how each cue is judged, not by how the cues are fused.

**Keywords:** multimodal emotion recognition; omni-modal language models; human label variation; cue combination; audio-visual perception

## 繁體中文

全模態（omni-modal）模型能從說話者的聲音與臉部判斷情緒，但它們的判斷在哪裡偏離人類？我們將四個 7–8B 開源全模態模型與人類投票分布比較；兩個資料集中，同一批影片分別在僅聽聲音、僅看臉部與音視覺並用三種條件下評分。以每票位元數衡量，音視覺影片上與人類的落差可拆成「單一線索落差」（各線索單獨被判斷的方式）與「整合落差」（兩個判斷被融合的方式）。單一線索落差佔總落差的大部分（三種整合規則下為 69–100%），主要來自臉部，因為人類的大部分資訊來自臉部。在受控的微調實驗中，以人類投票訓練主要修正的是這種單一線索判斷，無論訓練影片是單一線索還是音視覺。對這些模型而言，類人音視覺情緒判斷主要受限於如何判斷各個線索，而非如何融合線索。

**關鍵詞：** 多模態情緒辨識；全模態語言模型；人類標籤變異；線索整合；音視覺感知
