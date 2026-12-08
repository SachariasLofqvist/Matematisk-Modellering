import numpy as np
import pandas as pd

prio_tabeller = {
    1: pd.read_excel('Prio1.xlsx'),
    2: pd.read_excel('Prio2.xlsx'),
    3: pd.read_excel('Prio3.xlsx')
}

prioritetsvikt = {}

for prio, df in prio_tabeller.items():
    rad_grupp = (np.arange(len(df)) % 168) // 3
    vikt_per_grupp = df.groupby(rad_grupp).sum()
    prioritetsvikt[prio] = vikt_per_grupp

prioritetsvikt_summa = (
    prioritetsvikt[1]
    .add(prioritetsvikt[2], fill_value=0)
    .add(prioritetsvikt[3], fill_value=0)
)

prioritetsvikt_summa.to_excel('prioritetsvikt_summa.xlsx', index=False)