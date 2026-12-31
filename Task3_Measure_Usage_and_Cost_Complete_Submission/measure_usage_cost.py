"""Measure usage and estimated cost for the supplied practice dataset.
Assumption: unit_cost is treated as cost per GB of storage.
Because the source does not define currency or billing period, outputs are unitless estimates.
Run: python measure_usage_cost.py
Requires: pandas
"""
from pathlib import Path
import pandas as pd
HERE=Path(__file__).resolve().parent
INPUT=HERE/"original_practice_data.csv"
REQUIRED=["component","environment","requests","storage_gb","unit_cost"]

def validate(df):
    errors=[]
    if df is None or df.empty:
        return False,["Input is empty or missing"]
    if list(df.columns)!=REQUIRED:
        return False,["Required columns/schema do not match"]
    if df[REQUIRED].isnull().any().any():
        errors.append("Missing values found")
    if not df["component"].isin({"compute","storage","network"}).all():
        errors.append("Invalid component value")
    if not df["environment"].isin({"local","preview"}).all():
        errors.append("Invalid environment value")
    for col in ["requests","storage_gb","unit_cost"]:
        vals=pd.to_numeric(df[col],errors="coerce")
        if vals.isna().any(): errors.append(f"{col} must be numeric")
        elif (vals<0).any(): errors.append(f"{col} must be non-negative")
    req=pd.to_numeric(df["requests"],errors="coerce")
    if req.notna().all() and (req%1!=0).any():
        errors.append("requests must be a whole number")
    return len(errors)==0,errors

def main():
    df=pd.read_csv(INPUT)
    ok,errors=validate(df)
    if not ok: raise SystemExit("Input validation failed: "+"; ".join(errors))
    df["estimated_cost"]=df["storage_gb"]*df["unit_cost"]
    df.to_csv(HERE/"usage_cost_output.csv",index=False)
    df[["component","environment","requests","storage_gb","unit_cost","estimated_cost"]].to_csv(HERE/"usage_cost_detail.csv",index=False)
    total=pd.DataFrame([{
        "records":len(df),"total_requests":int(df["requests"].sum()),
        "total_storage_gb":int(df["storage_gb"].sum()),
        "estimated_cost_total":float(df["estimated_cost"].sum()),
        "average_estimated_cost_per_record":float(df["estimated_cost"].mean())
    }])
    total.to_csv(HERE/"usage_cost_summary.csv",index=False)
    df.groupby("component",as_index=False).agg(records=("component","size"),requests=("requests","sum"),storage_gb=("storage_gb","sum"),estimated_cost=("estimated_cost","sum")).to_csv(HERE/"cost_by_component.csv",index=False)
    df.groupby("environment",as_index=False).agg(records=("environment","size"),requests=("requests","sum"),storage_gb=("storage_gb","sum"),estimated_cost=("estimated_cost","sum")).to_csv(HERE/"cost_by_environment.csv",index=False)
    print("T01 | Normal input | PASS |",len(df),"records")
    empty_ok,empty_errors=validate(pd.DataFrame(columns=REQUIRED))
    print("T02 | Empty input |", "PASS" if not empty_ok else "FAIL", "|",empty_errors)
    invalid=df[REQUIRED].iloc[[0]].copy()   
    invalid.loc[invalid.index[0],"unit_cost"]=-1
    invalid_ok,invalid_errors=validate(invalid)
    print("T03 | Negative unit_cost |", "PASS" if not invalid_ok and any("non-negative" in e for e in invalid_errors) else "FAIL", "|",invalid_errors)
    print("\nUsage and cost summary:")
    print(total.to_string(index=False))
    print("\nAssumption: estimated_cost = storage_gb * unit_cost; currency and billing period are unspecified.")

if __name__=="__main__":
    main()
