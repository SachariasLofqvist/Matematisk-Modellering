import numpy as np
import pandas as pd 

TRANING_VECKOR = 156
SIM_VECKOR = 500
TIMMAER_PER_GRUPP = 3
ANTAL_GRUPPER = 168 // TIMMAER_PER_GRUPP

with pd.ExcelFile('larm_main_clean.xlsx') as xls:
    train_data = pd.read_excel(xls, sheet_name='träning')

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

    rad_grupp = (np.arange(len(df)) % 168) // TIMMAER_PER_GRUPP
    
    vikt_per_grupp = df.groupby(rad_grupp).sum()
    
    for grupp, rad in vikt_per_grupp.iterrows():
        for deso, vikt in rad.items():
            if vikt > 0:
                vikter_lista.append({
                    'GRUPP': int(grupp),
                    'PRIO': prio,
                    'DESO': deso,
                    'VIKT': float(vikt),
                })

komb = pd.DataFrame(vikter_lista)

komb["p"] = komb["VIKT"] / komb.groupby("GRUPP")["VIKT"].transform("sum")

antal_timmar = len(sim_tidslinje)
larm_timme = np.repeat(np.arange(antal_timmar), sim_tidslinje)
larm_grupp = (larm_timme % 168) // TIMMAER_PER_GRUPP
totalt_simulerade_larm = len(larm_timme)

slump_prio = np.empty(totalt_simulerade_larm, dtype=int)
slump_deso = np.empty(totalt_simulerade_larm, dtype=komb['DESO'].dtype)

for g in range(ANTAL_GRUPPER):
    mask = (larm_grupp == g)
    antal_i_grupp = mask.sum()

    if antal_i_grupp == 0:
        continue

    komb_g = komb[komb['GRUPP'] == g]
    idx = np.random.choice(len(komb_g), size=antal_i_grupp, p=komb_g['p'].values)

    slump_prio[mask] = komb_g['PRIO'].values[idx]
    slump_deso[mask] = komb_g['DESO'].values[idx]

grupp_etiketter = np.array([
    f"Dag {(g * 3) // 24 + 1} {(g * 3) % 24:02d}-{(g * 3) % 24 + 3:02d}"
    for g in range(ANTAL_GRUPPER)
])

sim_larm_df = pd.DataFrame({
    'TIMME': larm_timme,
    'VECKA': larm_timme // 168 + 1,
    'VECKOTIMME': larm_timme % 168,
    'TIDSGRUPP': grupp_etiketter[larm_grupp],
    'PRIO': slump_prio,
    'DESO': slump_deso,
})

sim_larm_df.to_excel("simulerade_larm.xlsx", index=False)
