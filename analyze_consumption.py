import pandas as pd
import numpy as np

def analyze(path='data/sim_energy.csv'):
    df = pd.read_csv(path)
    df['grid_import'] = np.clip(df['consumption_kW']-df['pv_generation_kW'],0,None)
    total = df['consumption_kW'].sum()
    pv = df['pv_generation_kW'].sum()
    grid = df['grid_import'].sum()
    print('Total consumo kWh:', total)
    print('PV total kWh:', pv)
    print('Importação da rede kWh:', grid)

if __name__=='__main__':
    analyze()
