# Install library (jika di Colab/Jupyter)
# !pip install scikit-fuzzy

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# =========================
# 1. DEFINISI VARIABEL
# =========================
info     = ctrl.Antecedent(np.arange(0, 101, 1), 'info')
syarat   = ctrl.Antecedent(np.arange(0, 101, 1), 'syarat')
petugas  = ctrl.Antecedent(np.arange(0, 101, 1), 'petugas')
sarpras  = ctrl.Antecedent(np.arange(0, 101, 1), 'sarpras')

kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan')

# =========================
# 2. MEMBERSHIP FUNCTION
# =========================

# Input (semua variabel input memiliki MF yang sama)
for var in [info, syarat, petugas, sarpras]:
    var['tidak_memuaskan'] = fuzz.trimf(var.universe, [0,   0,  75])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [60, 75,  90])
    var['memuaskan']       = fuzz.trimf(var.universe, [75, 100, 100])

# Output - Kepuasan Pelayanan [0 - 400]
kepuasan['tidak_memuaskan']  = fuzz.trimf(kepuasan.universe, [0,    0,   75])
kepuasan['kurang_memuaskan'] = fuzz.trimf(kepuasan.universe, [50,   75,  150])
kepuasan['cukup_memuaskan']  = fuzz.trimf(kepuasan.universe, [100, 175,  250])
kepuasan['memuaskan']        = fuzz.trimf(kepuasan.universe, [200, 275,  350])
kepuasan['sangat_memuaskan'] = fuzz.trimf(kepuasan.universe, [300, 400,  400])

# =========================
# 3. RULE BASE (SESUAI SOAL)
# =========================
rule1  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'],
                   kepuasan['tidak_memuaskan'])

rule2  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'],
                   kepuasan['tidak_memuaskan'])

rule3  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['tidak_memuaskan'] & sarpras['memuaskan'],
                   kepuasan['tidak_memuaskan'])

rule4  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'],
                   kepuasan['tidak_memuaskan'])

rule5  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'],
                   kepuasan['tidak_memuaskan'])

rule6  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['cukup_memuaskan'] & sarpras['memuaskan'],
                   kepuasan['cukup_memuaskan'])

rule7  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['memuaskan'] & sarpras['tidak_memuaskan'],
                   kepuasan['tidak_memuaskan'])

rule8  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['memuaskan'] & sarpras['cukup_memuaskan'],
                   kepuasan['cukup_memuaskan'])

rule9  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] &
                   petugas['memuaskan'] & sarpras['memuaskan'],
                   kepuasan['cukup_memuaskan'])

rule10 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] &
                   petugas['cukup_memuaskan'] & sarpras['memuaskan'],
                   kepuasan['memuaskan'])

rule11 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] &
                   petugas['memuaskan'] & sarpras['memuaskan'],
                   kepuasan['memuaskan'])

rule12 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan'] &
                   petugas['memuaskan'] & sarpras['memuaskan'],
                   kepuasan['sangat_memuaskan'])

rule13 = ctrl.Rule(info['memuaskan'] & syarat['memuaskan'] &
                   petugas['memuaskan'] & sarpras['memuaskan'],
                   kepuasan['sangat_memuaskan'])

# Rule fallback: menangani kombinasi input yang tidak tercakup 13 rule di atas
rule_fb = ctrl.Rule(info['tidak_memuaskan'] | syarat['tidak_memuaskan'] |
                    petugas['tidak_memuaskan'] | sarpras['tidak_memuaskan'],
                    kepuasan['kurang_memuaskan'])

# =========================
# 4. SISTEM FUZZY
# =========================
sistem_ctrl = ctrl.ControlSystem([
    rule1, rule2, rule3, rule4, rule5, rule6, rule7,
    rule8, rule9, rule10, rule11, rule12, rule13, rule_fb
])
simulasi = ctrl.ControlSystemSimulation(sistem_ctrl)

# =========================
# 5. INPUT DATA (SESUAI SOAL)
# =========================
simulasi.input['info']    = 80
simulasi.input['syarat']  = 60
simulasi.input['petugas'] = 50
simulasi.input['sarpras'] = 90

# =========================
# 6. PROSES
# =========================
simulasi.compute()

# =========================
# 7. OUTPUT
# =========================
print("=== HASIL PERHITUNGAN ===")
print("Kejelasan Informasi   :", 80)
print("Kejelasan Persyaratan :", 60)
print("Kemampuan Petugas     :", 50)
print("Ketersediaan Sarpras  :", 90)
print(f"Kepuasan Pelayanan    : {simulasi.output['kepuasan']:.2f}")

# =========================
# 8. VISUALISASI
# =========================
kepuasan.view(sim=simulasi)
plt.show()