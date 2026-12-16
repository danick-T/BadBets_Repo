import os 
from datetime import datetime
import pandas as pd
import numpy as np

raw_data = r"C:\Users\Danic\Desktop\Projects\BadBets\BadBets_Repo\data\raw"

def make_DataFrame(data_path):
    listdir = os.listdir(data_path)
    all_data = []
    current_year_short = datetime.now().strftime("%y")
    for f in listdir:
        path = os.path.join(data_path,f)
        season = os.path.splitext(f)[0] #pak het eerste deel van E0_2000.csv => E0_2000
        try:
            header = pd.read_csv(path,encoding="latin1",nrows=0).columns
            csv = pd.read_csv(path,encoding="latin1",engine="python",on_bad_lines=lambda row: row[:len(header)])
            csv["season"] = f"{season}"
            csv["Date"] = pd.to_datetime(csv["Date"],dayfirst=False,format="mixed")
            all_data.append(csv)
        except Exception as e:
            print(f"Error in {f}: {e}")

    df = pd.concat(all_data,ignore_index=True)

    features = [
        "match_id",
        "season",
        "Date",
        "HomeTeam",
        "AwayTeam",
        #home team goals & away team goals
        "FTHG","FTAG",
        #winner 
        "FTR",
        # expected goals
        "HxG","AxG",
        # odds
        "B365H","B365D","B365A",
        "BWH","BWD","BWA"
    ]

    df = df.sort_values("Date").reset_index(drop=True)
    df = df.reindex(columns=features)
    df["match_id"] = df.index
    #bekijken of alle datasets ingeladen worden
    #print(f"shape before NA drop: {df.shape}")
    #print(df[df["Date"].isna()]) # de reden dat er 697 rijen missen is omdat deze waarden in de csv ook leeg zijn
    df = df.dropna(subset=["HomeTeam", "AwayTeam"])
    #print(f"shape after NA drop: {df.shape}")
    #print(df.head(5))

    return df

make_DataFrame(raw_data)
