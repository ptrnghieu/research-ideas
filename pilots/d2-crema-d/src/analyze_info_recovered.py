"""Share of people's information each cue's answer recovers: (calibrated model - base rates) / (human reference - base
rates), per condition. Base rates and human reference as in Table 1 (analyze_full.py); calibrated scores cross-fitted
(analysis_review4.md section D). Run: python analyze_info_recovered.py"""
base = {"CREMA-D": (-2.27, -2.53), "RAVDESS": (-2.97, -2.97)}
ref = {"CREMA-D": (-1.78, -1.54), "RAVDESS": (-1.75, -1.43)}
cal = {("Qwen2.5-Omni", "CREMA-D"): (-2.07, -1.98), ("MiniCPM-o 4.5", "CREMA-D"): (-2.10, -1.99),
       ("MiniCPM-o 2.6", "CREMA-D"): (-2.12, -2.10), ("Baichuan-Omni-1.5", "CREMA-D"): (-2.27, -1.98),
       ("Qwen2.5-Omni", "RAVDESS"): (-2.48, -2.45), ("MiniCPM-o 4.5", "RAVDESS"): (-2.74, -2.50),
       ("MiniCPM-o 2.6", "RAVDESS"): (-2.75, -2.47), ("Baichuan-Omni-1.5", "RAVDESS"): (-2.94, -2.57)}
print("| Model | Dataset | people's information A / V (bits) | recovered A | recovered V |\n|---|---|---|---|---|")
for (m, ds), (a, v) in cal.items():
    ia, iv = ref[ds][0] - base[ds][0], ref[ds][1] - base[ds][1]
    print(f"| {m} | {ds} | {ia:.2f} / {iv:.2f} | {(a - base[ds][0]) / ia:.0%} | {(v - base[ds][1]) / iv:.0%} |")
