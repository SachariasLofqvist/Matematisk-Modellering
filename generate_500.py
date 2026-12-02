import numpy as np
import pandas as pd 

TRANING_VECKOR = 156
SIM_VECKOR = 500

with pd.ExcelFile('larm_main_clean.xlsx') as xls:
    train_data = pd.read_excel(xls, sheet_name='träning').drop(0)

prio_tabeller = {
    1: pd.read_excel('Prio1.xlsx'),
    2: pd.read_excel('Prio2.xlsx'),
    3: pd.read_excel('Prio3.xlsx')
}

timmar_träning = (train_data['TID'].astype(float) // 3600).astype(int) % 168
tot_larm_träning = np.bincount(timmar_träning, minlength=168)
lambda_hat = tot_larm_träning / TRANING_VECKOR

sim_veckor = np.random.poisson(lambda_hat, size=(SIM_VECKOR, 168))
sim_tidslinje = sim_veckor.ravel()

vikter_lista = []

for prio, df in prio_tabeller.items():

    vikt_per_deso = df.sum(axis=0)
    
    for deso, vikt in vikt_per_deso.items():
        vikter_lista.append({
            'PRIO': prio,
            'DESO': deso,
            'VIKT': float(vikt)
        })

komb = pd.DataFrame(vikter_lista)
komb["p"] = komb["VIKT"] / komb["VIKT"].sum()

antal_timmar = len(sim_tidslinje)
larm_timme = np.repeat(np.arange(antal_timmar), sim_tidslinje)
totalt_simulerade_larm = len(larm_timme)

slump_idx = np.random.choice(len(komb), size=totalt_simulerade_larm, p=komb["p"].values)
slump_prio = komb["PRIO"].values[slump_idx]
slump_deso = komb["DESO"].values[slump_idx]

sim_larm_df = pd.DataFrame({
    "TIMME": larm_timme,
    "VECKA": larm_timme // 168 + 1,
    "VECKOTIMME": larm_timme % 168,
    "PRIO": slump_prio,
    "DESO": slump_deso,
})

sim_larm_df.to_excel("simulerade_larm.xlsx", index=False)
