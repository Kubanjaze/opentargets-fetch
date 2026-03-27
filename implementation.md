# Phase 85 — OpenTargets API (v1.1)

## Goal
Query the Open Targets Platform GraphQL API for disease associations of a target gene (KRAS) and display results.

## CLI
```bash
PYTHONUTF8=1 python main.py --ensembl-id ENSG00000133703 --limit 25
```

## Outputs
- `output/disease_associations.csv` — disease name + association score (25 rows)
- Console table of top disease associations

## Logic
1. POST GraphQL query to `https://api.platform.opentargets.org/api/v4/graphql`
2. Query with variables for ensemblId and page size
3. Parse response, extract disease name/id and score
4. Sort by score descending, save CSV

## Key Concepts
- GraphQL API with variables
- Open Targets Platform disease-target associations
- POST requests with JSON body

## Verification Checklist
- [x] `--help` works
- [x] GraphQL query returns valid response
- [x] CSV saved with disease name and score columns
- [x] Console prints top associations

## Results
- KRAS has 1815 total disease associations in Open Targets
- Top association: Noonan syndrome 3 (score 0.826)
- Strong cancer associations: NSCLC (0.809), gastric (0.768), AML (0.755)
- RASopathies well-represented (Noonan, CFC syndrome)

## Deviations
- None — API worked as expected

## Risks
- Open Targets API may change schema
- Rate limiting possible
