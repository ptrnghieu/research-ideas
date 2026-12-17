# Bilingual abstract: Through Human Eyes and Ears (v16)

The English abstract is the one in `main.tex` (146 words; ICME 2027 asks for about 100-150 and requires the CMT form to match the PDF).
Paste it into CMT exactly as below. The zh-TW abstract covers the same points in the same order.

## English (146 words)

Omni-modal models now judge emotion from a speaker's voice and face, but where do their judgements part from people's? We compare four open omni-modal models with human vote distributions collected separately for voice-only, face-only and audio-visual presentations of the same clips, on two datasets. Measured in bits per human vote, the gap to people on audio-visual clips splits into a perception gap, arising from how each cue is judged on its own, and a combination gap, arising from how the two judgements are fused. The perception gap accounts for 69–100% of the total, after calibration and under three pooling rules, and stems mostly from the face. Causally, fine-tuning on single-cue clips transfers to audio-visual judgements, whereas fine-tuning on audio-visual clips barely improves single-cue ones. Human-like audio-visual emotion judgement is thus limited mainly by perception, and single-cue human votes, far easier to collect, offer a practical remedy.

**Keywords:** multimodal emotion recognition; omni-modal language models; human label variation; cue combination; audio-visual perception

## 繁體中文

全模態（omni-modal）模型已被用來從說話者的聲音與臉部判斷情緒，但它們的判斷在哪裡偏離人類？我們將四個開源全模態模型與人類投票分布比較；兩個資料集中，同一批影片分別在僅聽聲音、僅看臉部與音視覺並用三種條件下由不同評分者評分。以每票位元數衡量，音視覺影片上與人類的落差可拆成「感知落差」（各線索單獨被判斷的方式）與「整合落差」（兩個判斷被融合的方式）。經校準後、在三種整合規則下，感知落差佔總落差的 69–100%，且主要來自臉部。因果實驗顯示，以單一線索影片微調可轉移到音視覺判斷，而以音視覺影片微調幾乎無法改善單一線索判斷。因此，類人音視覺情緒判斷主要受限於感知；而更容易蒐集的單一線索人類投票提供了實際可行的改進途徑。

**關鍵詞：** 多模態情緒辨識；全模態語言模型；人類標籤變異；線索整合；音視覺感知
