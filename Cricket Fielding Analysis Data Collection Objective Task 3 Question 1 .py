import pandas as pd
import random

# ==========================================================
# Read CSV File
# ==========================================================

df = pd.read_csv("DC_Fielding_Analysis_20Overs_Final.csv")

print("="*70)
print("DELHI CAPITALS FIELDING ANALYSIS")
print("="*70)

print("\nDataset Loaded Successfully!\n")

print("Tournament :", df["Tournament"].iloc[0])
print("Match      :", df["Match"].iloc[0])
print("Match No.  :", df["Match No."].iloc[0])
print("Venue      :", df["Venue"].iloc[0])
print("Team       :", df["Team"].iloc[0])

print("\nTotal Rows :", len(df))
print("Total Columns :", len(df.columns))

# ==========================================================
# Performance Score Weightages
# ==========================================================

WCP = 1      # Clean Pick
WGT = 1      # Good Throw
WC = 5       # Catch
WDC = -5     # Drop Catch
WST = 5      # Stumping
WRO = 6      # Run Out
WMRO = -3    # Missed Run Out
WDH = 2      # Direct Hit

# ==========================================================
# Randomly Select 3 Players
# ==========================================================

players = df["Player Name"].dropna().unique().tolist()

selected_players = random.sample(players, 3)

print("\nSelected Players")

for p in selected_players:
    print("-", p)

results = []

# ==========================================================
# Performance Calculation
# ==========================================================

for player in selected_players:

    pdata = df[df["Player Name"] == player]

    CP = (pdata["Pick"] == "Clean Pick").sum()

    GT = (pdata["Pick"] == "Good Throw").sum()

    C = (pdata["Pick"] == "Catch").sum()

    DC = (pdata["Pick"] == "Drop Catch").sum()

    ST = (pdata["Throw"] == "Stumping").sum()

    RO = (pdata["Throw"] == "Run Out").sum()

    MRO = (pdata["Throw"] == "Missed Run Out").sum()

    DH = pdata["Short Description"].str.contains(
        "Direct hit",
        case=False,
        na=False
    ).sum()

    RS = pdata["Runs"].sum()

    PS = (
        (CP * WCP)
        + (GT * WGT)
        + (C * WC)
        + (DC * WDC)
        + (ST * WST)
        + (RO * WRO)
        + (MRO * WMRO)
        + (DH * WDH)
        + RS
    )

    results.append({

        "Player": player,
        "Clean Picks": CP,
        "Good Throws": GT,
        "Catches": C,
        "Dropped Catches": DC,
        "Stumpings": ST,
        "Run Outs": RO,
        "Missed Run Outs": MRO,
        "Direct Hits": DH,
        "Runs Saved": RS,
        "Performance Score": PS

    })

# ==========================================================
# Create Result Table
# ==========================================================

result_df = pd.DataFrame(results)

result_df = result_df.sort_values(
    by="Performance Score",
    ascending=False
)

result_df.reset_index(drop=True, inplace=True)

result_df.index = result_df.index + 1

print("\n")
print("="*70)
print("FIELDING PERFORMANCE ANALYSIS")
print("="*70)

print(result_df)

# ==========================================================
# Best Player
# ==========================================================

best_player = result_df.iloc[0]

print("\n")
print("="*70)
print("BEST FIELDER")
print("="*70)

print("Player :", best_player["Player"])
print("Performance Score :", best_player["Performance Score"])

# ==========================================================
# Save Results
# ==========================================================

result_df.to_excel(
    "Fielding_Performance_Analysis.xlsx",
    index=False
)

result_df.to_csv(
    "Fielding_Performance_Analysis.csv",
    index=False
)

print("\nAnalysis Completed Successfully!")

print("Excel File Saved : Fielding_Performance_Analysis.xlsx")
print("CSV File Saved   : Fielding_Performance_Analysis.csv")