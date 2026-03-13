import pandas as pd

df = pd.read_csv("dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv")

big_df = pd.concat([df]*120, ignore_index=True)

big_df["customerID"] = big_df.index.astype(str)

big_df.to_csv("dataset/telco_big.csv", index=False)

print("Rows:", len(big_df))