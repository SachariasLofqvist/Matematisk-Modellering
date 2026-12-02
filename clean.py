import pandas as pd

df = pd.read_excel('larm_main.xlsx')

df_clean = df.dropna()

mask_swap = df_clean['X'] > df_clean['Y']
df_clean.loc[mask_swap, ['X', 'Y']] = df_clean.loc[mask_swap, ['Y', 'X']].values

mask_swap_dest = df_clean['DEST_X'] > df_clean['DEST_Y']
df_clean.loc[mask_swap_dest, ['DEST_X', 'DEST_Y']] = df_clean.loc[mask_swap_dest, ['DEST_Y', 'DEST_X']].values

x_min, x_max = 250000, 950000
y_min, y_max = 6100000, 7700000

df_clean = df_clean[
    (df_clean['X'].between(x_min, x_max)) &
    (df_clean['Y'].between(y_min, y_max)) &
    (df_clean['DEST_X'].between(x_min, x_max) | (df_clean['DEST_X'] == 0)) &
    (df_clean['DEST_Y'].between(y_min, y_max) | (df_clean['DEST_Y'] == 0))
]

df_clean.to_excel('larm_main_clean.xlsx', index=False)