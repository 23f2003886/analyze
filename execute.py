import json

import pandas as pd

def main():
    # Read the data
    df = pd.read_excel("data.xlsx")

    # Compute revenue
    df["revenue"] = df["unit_price"] * df["quantity"]

    # Group by region
    revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()

    # Save results
    result = {
        "row_count": len(revenue_by_region),
        "regions": revenue_by_region.to_dict(orient="records")
    }

    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()