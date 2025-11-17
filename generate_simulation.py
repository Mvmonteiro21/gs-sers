import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate():
    np.random.seed(42)
    start = datetime(2025, 10, 1)
    periods = 24*30
    timestamps = [start + timedelta(hours=i) for i in range(periods)]
    occ = np.clip(np.random.uniform(0,1,periods)*0.9,0.05,1)
    temp = 22 + 6*np.sin(np.linspace(0,4*np.pi,periods))
    lighting = 10*(0.5+occ)
    plug = 15*(0.4+occ)
    hvac = 25*(0.3+occ)*(1+0.03*np.maximum(temp-22,0))
    pv = np.array([40*max(0,np.sin((t.hour-6)/12*np.pi)) if 6<=t.hour<=18 else 0 for t in timestamps])
    df = pd.DataFrame({
        'timestamp': timestamps,
        'occupancy': occ,
        'temp_C': temp,
        'lighting_kW': lighting,
        'plug_kW': plug,
        'hvac_kW': hvac,
        'pv_generation_kW': pv
    })
    df['consumption_kW'] = df['lighting_kW']+df['plug_kW']+df['hvac_kW']
    df.to_csv('data/sim_energy.csv', index=False)

if __name__=='__main__':
    generate()
