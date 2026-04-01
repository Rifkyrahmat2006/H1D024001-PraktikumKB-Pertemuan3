# Install library (jika di Colab/Jupyter)
!pip install scikit-fuzzy

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# =========================
# 1. DEFINISI VARIABEL
# =========================
barang = ctrl.Antecedent(np.arange(0, 101, 1), 'barang')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga = ctrl.Antecedent(np.arange(0, 100001, 1000), 'harga')
profit = ctrl.Antecedent(np.arange(0, 4000001, 10000), 'profit')

stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')

# =========================
# 2. MEMBERSHIP FUNCTION
# =========================

# Barang Terjual
barang['rendah'] = fuzz.trimf(barang.universe, [0, 0, 50])
barang['sedang'] = fuzz.trimf(barang.universe, [25, 50, 75])
barang['tinggi'] = fuzz.trimf(barang.universe, [50, 100, 100])

# Permintaan
permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 150])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [75, 150, 225])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [150, 300, 300])

# Harga
harga['murah'] = fuzz.trimf(harga.universe, [0, 0, 50000])
harga['sedang'] = fuzz.trimf(harga.universe, [25000, 50000, 75000])
harga['mahal'] = fuzz.trimf(harga.universe, [50000, 100000, 100000])

# Profit
profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 2000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 3000000])
profit['tinggi'] = fuzz.trimf(profit.universe, [2000000, 4000000, 4000000])

# Stok (Output)
stok['sedang'] = fuzz.trimf(stok.universe, [0, 500, 800])
stok['banyak'] = fuzz.trimf(stok.universe, [500, 1000, 1000])

# =========================
# 3. RULE BASE (SESUAI SOAL)
# =========================
rule1 = ctrl.Rule(barang['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])

rule2 = ctrl.Rule(barang['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])

rule3 = ctrl.Rule(barang['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])

rule4 = ctrl.Rule(barang['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])

rule5 = ctrl.Rule(barang['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])

rule6 = ctrl.Rule(barang['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

# =========================
# 4. SISTEM FUZZY
# =========================
sistem_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
simulasi = ctrl.ControlSystemSimulation(sistem_ctrl)

# =========================
# 5. INPUT DATA (SESUAI SOAL)
# =========================
simulasi.input['barang'] = 80
simulasi.input['permintaan'] = 255
simulasi.input['harga'] = 25000
simulasi.input['profit'] = 3500000

# =========================
# 6. PROSES
# =========================
simulasi.compute()

# =========================
# 7. OUTPUT
# =========================
print("=== HASIL PERHITUNGAN ===")
print("Barang Terjual :", 80)
print("Permintaan     :", 255)
print("Harga          :", 25000)
print("Profit         :", 3500000)
print(f"Stok Optimal   : {simulasi.output['stok']:.2f}")

# =========================
# 8. VISUALISASI
# =========================
stok.view(sim=simulasi)
plt.show()