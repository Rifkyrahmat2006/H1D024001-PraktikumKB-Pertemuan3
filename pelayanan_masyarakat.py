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
# 3. RULE BASE (81 RULE)
# =========================
rule1  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['kurang_memuaskan'])
rule2  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule3  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['cukup_memuaskan'])
rule4  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule5  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule6  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['cukup_memuaskan'])
rule7  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule8  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule9  = ctrl.Rule(info['tidak_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule10 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule11 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule12 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['cukup_memuaskan'])
rule13 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule14 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule15 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule16 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule17 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule18 = ctrl.Rule(info['tidak_memuaskan'] & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule19 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule20 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule21 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule22 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule23 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule24 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule25 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule26 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule27 = ctrl.Rule(info['tidak_memuaskan'] & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule28 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule29 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule30 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['cukup_memuaskan'])
rule31 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule32 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule33 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule34 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule35 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule36 = ctrl.Rule(info['cukup_memuaskan'] & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule37 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule38 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule39 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule40 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule41 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule42 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule43 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule44 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule45 = ctrl.Rule(info['cukup_memuaskan'] & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule46 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule47 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule48 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule49 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule50 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule51 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule52 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule53 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule54 = ctrl.Rule(info['cukup_memuaskan'] & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule55 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule56 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['cukup_memuaskan'])
rule57 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule58 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule59 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule60 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule61 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule62 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule63 = ctrl.Rule(info['memuaskan']       & syarat['tidak_memuaskan'] & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule64 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['cukup_memuaskan'])
rule65 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule66 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['memuaskan'])
rule67 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule68 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule69 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule70 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule71 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule72 = ctrl.Rule(info['memuaskan']       & syarat['cukup_memuaskan'] & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule73 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule74 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['memuaskan'])
rule75 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['tidak_memuaskan'] & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule76 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['tidak_memuaskan'], kepuasan['memuaskan'])
rule77 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule78 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['cukup_memuaskan'] & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])
rule79 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['tidak_memuaskan'], kepuasan['sangat_memuaskan'])
rule80 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['cukup_memuaskan'], kepuasan['sangat_memuaskan'])
rule81 = ctrl.Rule(info['memuaskan']       & syarat['memuaskan']       & petugas['memuaskan']       & sarpras['memuaskan'],       kepuasan['sangat_memuaskan'])

# =========================
# 4. SISTEM FUZZY
# =========================
sistem_ctrl = ctrl.ControlSystem([
    rule1,  rule2,  rule3,  rule4,  rule5,  rule6,  rule7,  rule8,  rule9,
    rule10, rule11, rule12, rule13, rule14, rule15, rule16, rule17, rule18,
    rule19, rule20, rule21, rule22, rule23, rule24, rule25, rule26, rule27,
    rule28, rule29, rule30, rule31, rule32, rule33, rule34, rule35, rule36,
    rule37, rule38, rule39, rule40, rule41, rule42, rule43, rule44, rule45,
    rule46, rule47, rule48, rule49, rule50, rule51, rule52, rule53, rule54,
    rule55, rule56, rule57, rule58, rule59, rule60, rule61, rule62, rule63,
    rule64, rule65, rule66, rule67, rule68, rule69, rule70, rule71, rule72,
    rule73, rule74, rule75, rule76, rule77, rule78, rule79, rule80, rule81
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