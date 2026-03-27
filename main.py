"""Phase 85 — OpenTargets API: Query disease associations for a target gene."""
import sys
import os

if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

import argparse
import requests
import pandas as pd


GRAPHQL_URL = "https://api.platform.opentargets.org/api/v4/graphql"


def query_disease_associations(ensembl_id: str, limit: int = 25) -> pd.DataFrame:
    """Query Open Targets for disease associations of a target."""
    query = """
    query targetDiseases($ensemblId: String!, $size: Int!) {
      target(ensemblId: $ensemblId) {
        approvedSymbol
        associatedDiseases(page: {size: $size, index: 0}) {
          count
          rows {
            disease {
              id
              name
            }
            score
          }
        }
      }
    }
    """
    variables = {"ensemblId": ensembl_id, "size": limit}
    resp = requests.post(
        GRAPHQL_URL,
        json={"query": query, "variables": variables},
        timeout=30,
    )
    resp.raise_for_status()
    data = resp.json()

    if "errors" in data:
        print(f"GraphQL errors: {data['errors']}")
        return pd.DataFrame()

    target = data.get("data", {}).get("target")
    if not target:
        print(f"No target found for {ensembl_id}")
        return pd.DataFrame()

    symbol = target["approvedSymbol"]
    assoc = target["associatedDiseases"]
    print(f"Target: {symbol} — {assoc['count']} total disease associations")

    rows = []
    for r in assoc["rows"]:
        rows.append({
            "disease_id": r["disease"]["id"],
            "disease_name": r["disease"]["name"],
            "association_score": r["score"],
        })
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(
        description="Query Open Targets Platform for disease associations of a target gene.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--ensembl-id", default="ENSG00000133703", help="Ensembl gene ID (default: KRAS)")
    parser.add_argument("--limit", type=int, default=25, help="Max disease associations to retrieve")
    args = parser.parse_args()

    os.makedirs("output", exist_ok=True)

    print(f"Querying Open Targets for {args.ensembl_id}...")
    df = query_disease_associations(args.ensembl_id, args.limit)

    if df.empty:
        print("No data returned. Exiting.")
        return

    df = df.sort_values("association_score", ascending=False)
    print(f"\nTop {len(df)} disease associations:")
    print(df.to_string(index=False))

    csv_path = "output/disease_associations.csv"
    df.to_csv(csv_path, index=False)
    print(f"\nSaved: {csv_path}")


if __name__ == "__main__":
    main()
