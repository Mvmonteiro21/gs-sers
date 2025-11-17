import pandas as pd

def apply_rules(path='data/sim_energy.csv'):
    df = pd.read_csv(path)
    df['lighting_kW_after'] = df['lighting_kW'] * np.where(df['occupancy']<0.3,0.7,1)
    df['hvac_kW_after'] = df['hvac_kW'] * np.where(df['occupancy']<0.2,0.75,1)
    df['consumption_after'] = df['lighting_kW_after']+df['plug_kW']+df['hvac_kW_after']
    df['grid_after'] = np.clip(df['consumption_after']-df['pv_generation_kW'],0,None)
    df.to_csv('data/sim_energy_with_measures.csv', index=False)

if __name__=='__main__':
    apply_rules()
