import pandas as pd
import os

# Define paths
data_dir = "data/raw/Git_VED/Data"
ice_hev_excel = os.path.join(data_dir, "VED_Static_Data_ICE&HEV.xlsx")
phev_ev_excel = os.path.join(data_dir, "VED_Static_Data_PHEV&EV.xlsx")

ice_hev_csv = os.path.join(data_dir, "VED_Static_Data_ICE_HEV.csv")
phev_ev_csv = os.path.join(data_dir, "VED_Static_Data_PHEV_EV.csv")

print("Converting ICE & HEV Static Data...")
df_ice = pd.read_excel(ice_hev_excel)
df_ice.to_csv(ice_hev_csv, index=False)
print(f"Saved {ice_hev_csv}")

print("Converting PHEV & EV Static Data...")
df_ev = pd.read_excel(phev_ev_excel)
df_ev.to_csv(phev_ev_csv, index=False)
print(f"Saved {phev_ev_csv}")

print("Excel to CSV conversion completed successfully!")
