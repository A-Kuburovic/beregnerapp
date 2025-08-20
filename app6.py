import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

st.title("Skatteberegning - Stacked Histogram")

# === Brugerinptut ===
x = st.number_input("Indtast stigning pr. iteration (kr.):", min_value=0.0, value=50000.0, step=1000.0)
n = st.number_input("Indtast antal iterationer (maks 25):", min_value=1, max_value=25, value=10, step=1)

# === Satser ===
S1 = 0.12   # Bundskat
S2 = 0.25   # Kommuneskat (af C)
S3 = 0.075  # Topskat A-C
S4 = 0.05   # Topskat D
B1 = 611_800
B2 = 50_500
B3 = 750_000
B4 = 2_600_000

# --- Lister til data ---
A_list = []
bund_list = []
kommune_list = []
topA_list = []
topB_list = []
topC_list = []
topD_list = []
total_list = []

# --- Beregninger ---
for i in range(n):
    A = B1 + i * x
    B = B2 + i * x * 0.1
    C = A - B - 50_000  # Skattepligtig indkomst

    Result1 = A * S1                    # Bundskat
    Result2 = C * S2                    # Kommuneskat af C
    Result3 = max(0, A - B1) * S3       # Topskat A
    Result4 = max(0, B - B2) * S3       # Topskat B
    Result5 = max(0, A - B3) * S3       # Topskat C
    Result6 = max(0, A - B4) * S4       # Topskat D
    Total = Result1 + Result2 + Result3 + Result4 + Result5 + Result6

    A_list.append(A)
    bund_list.append(Result1)
    kommune_list.append(Result2)
    topA_list.append(Result3)
    topB_list.append(Result4)
    topC_list.append(Result5)
    topD_list.append(Result6)
    total_list.append(Total)

# --- Funktion til at formatere tal ---
def dk_format(value):
    return format(value, ",.0f").replace(",", ".")

# --- Stacked bar chart ---
fig, ax = plt.subplots(figsize=(12,6))
bar_width = 0.8

bottom_b = [0]*n
ax.bar(range(n), bund_list, width=bar_width, color='#37003C', label='Bundskat', bottom=bottom_b)

bottom_k = [b for b in bund_list]
ax.bar(range(n), kommune_list, width=bar_width, color='#29E1FF', label='Kommuneskat', bottom=bottom_k)

bottom_topA = [b+k for b,k in zip(bund_list, kommune_list)]
ax.bar(range(n), topA_list, width=bar_width, color='#02F7C8', label='Topskat A', bottom=bottom_topA)

bottom_topB = [b+k+t for b,k,t in zip(bund_list, kommune_list, topA_list)]
ax.bar(range(n), topB_list, width=bar_width, color='#53A9FF', label='Topskat B', bottom=bottom_topB)

bottom_topC = [b+k+t+tb for b,k,t,tb in zip(bund_list, kommune_list, topA_list, topB_list)]
ax.bar(range(n), topC_list, width=bar_width, color='#00BA5C', label='Topskat C', bottom=bottom_topC)

bottom_topD = [b+k+t+tb+tc for b,k,t,tb,tc in zip(bund_list, kommune_list, topA_list, topB_list, topC_list)]
ax.bar(range(n), topD_list, width=bar_width, color='#EDF1F9', label='Topskat D', bottom=bottom_topD)

# --- Labels og format ---
ax.set_title("Udvikling i Skatter - Stacked Histogram")
ax.set_xlabel("Iteration")
ax.set_ylabel("Skat (kr.)")
ax.set_xticks(range(n))
ax.set_xticklabels([dk_format(a) for a in A_list], rotation=45)
ax.yaxis.set_major_formatter(ScalarFormatter())
ax.ticklabel_format(style='plain', axis='y')
ax.grid(axis='y')
ax.legend()

st.pyplot(fig)

# --- Viser data som tabel ---
import pandas as pd
data = {
    "A (Indkomst)": [dk_format(a) for a in A_list],
    "Bundskat": [dk_format(b) for b in bund_list],
    "Kommuneskat": [dk_format(k) for k in kommune_list],
    "Topskat A": [dk_format(t) for t in topA_list],
    "Topskat B": [dk_format(t) for t in topB_list],
    "Topskat C": [dk_format(t) for t in topC_list],
    "Topskat D": [dk_format(t) for t in topD_list],
    "Total Skat": [dk_format(t) for t in total_list],
}
df = pd.DataFrame(data)
st.dataframe(df)
