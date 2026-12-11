"""Render the published measurements; requires matplotlib."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
s = json.loads((root/'results/qwen4-2026-12-11/summary.json').read_text())
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 13, 'axes.spines.top': False,
                     'axes.spines.right': False, 'axes.spines.left': False})
fig, axs = plt.subplots(1, 3, figsize=(15, 6.5))
fig.patch.set_facecolor('#f5f7fb')
fig.suptitle('Qwen 4 en un laptop con RTX 5070 de 8 GB', x=.065, y=.95, ha='left', fontsize=23, weight='bold', color='#142738')
fig.text(.065, .865, 'Mismo GGUF UD-Q4_K_M · 100K de contexto configurado · llama.cpp b12973', fontsize=13, color='#526276')
series = [
 ('Generación High', [s['comparison_high']['original_decode_tps'], s['comparison_high']['selected_decode_tps']], 'tok/s · más es mejor', '+45,3%'),
 ('Prefill a ~17K', [s['comparison_17k']['original_prefill_tps'], s['comparison_17k']['selected_prefill_tps']], 'tok/s · más es mejor', '+75,3%'),
 ('Solicitud a ~17K', [s['comparison_17k']['original_total_seconds'], s['comparison_17k']['selected_total_seconds']], 'segundos · menos es mejor', '−40,4%'),
]
for ax, (title, values, unit, change) in zip(axs, series):
 ax.set_facecolor('#f5f7fb')
 bars=ax.bar(['Original', 'Ajustada'], values, width=.56, color=['#94a3b8','#127c80'])
 ax.set_title(title, fontsize=16, weight='bold', loc='left', pad=30)
 ax.set_ylim(0,max(values)*1.33)
 ax.tick_params(axis='y', left=False, labelsize=10, colors='#526276')
 ax.tick_params(axis='x', length=0)
 ax.grid(axis='y', alpha=.13);ax.set_axisbelow(True)
 for bar, v in zip(bars, values):ax.text(bar.get_x()+bar.get_width()/2,v+max(values)*.035,f'{v:.1f}',ha='center',weight='bold',fontsize=16,color='#142738')
 ax.set_xlabel(unit, fontsize=10, labelpad=10)
 ax.text(.99,1.05,change,transform=ax.transAxes,ha='right',color='#127c80',weight='bold',fontsize=16)
fig.subplots_adjust(left=.065,right=.96,bottom=.31,top=.72,wspace=.36)
fig.text(.065,.17,'Ajustada: MTP1 · caché MoE 1 GiB · CPU share de fallos 0,95 · microbatch 512',fontsize=12,weight='bold',color='#142738')
fig.text(.065,.105,'High: 2 prompts cortos, salida limitada a 192 tokens; incluye razonamiento. Largo: thinking off, hasta 192 tokens de salida.\nPrueba exploratoria en un solo equipo, perfil performance. No mide calidad, tareas completas ni compactación.',fontsize=10,color='#526276',linespacing=1.5)
fig.text(.065,.035,'11 dic 2026 · github.com/apg10/qwen_3.6 · papers/03-qwen4-tuning-20261211.md',fontsize=9,color='#526276')
fig.savefig(root/'results/qwen4-2026-12-11/comparison.png',dpi=180,facecolor=fig.get_facecolor())
fig.savefig(root/'results/qwen4-2026-12-11/comparison.svg',facecolor=fig.get_facecolor())

svg = root/"results/qwen4-2026-12-11/comparison.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")
