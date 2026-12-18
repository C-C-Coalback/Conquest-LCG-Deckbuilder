import pandas as pd
import os
import various_lists
from conquestdb.cardscode import Initfunctions


card_array = Initfunctions.init_player_cards()
planet_array = Initfunctions.init_planet_cards()
cards_dict = various_lists.get_cards_dict()
planets_dict = various_lists.get_planets_dict()
df = pd.DataFrame([x.as_dict() for x in card_array])
planet_df = pd.DataFrame([x.as_dict() for x in planet_array])


def save_as_csv():
    new_df = df.copy()
    quantities = []
    for _, r in new_df.iterrows():
        quantity_count = 3
        if r["card type"] == "Warlord" or r["card type"] == "Synapse":
            quantity_count = 1
        elif r["card type"] == "Token":
            quantity_count = 10
        elif "Pledge" in r["traits"]:
            quantity_count = 1
        elif r["loyalty"] == "Signature":
            found = False
            for _, r_2 in new_df.iterrows():
                if r_2["card type"] == "Warlord":
                    sig_squad = cards_dict[r_2["name"]].signature_squad
                    for a in range(len(sig_squad)):
                        if r["name"] in sig_squad[a]:
                            quantity_count = int(sig_squad[a][0])
                            found = True
                if found:
                    break
        quantities.append(quantity_count)
    print(quantities)
    new_df["useful_quantities"] = quantities
    new_df.to_csv(os.getcwd() + "/conquestdb_card_data.csv")
    new_planet_df = planet_df.copy()
    quantities = [1 for _ in range(new_planet_df.shape[0])]
    new_planet_df["useful_quantities"] = quantities
    new_planet_df.to_csv(os.getcwd() + "/conquest_planet_data.csv")


save_as_csv()