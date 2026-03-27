# Phase 85 — OpenTargets API (v1.0)

## Goal
Query the Open Targets Platform GraphQL API for disease associations of a target gene (KRAS) and display results.

## CLI
```bash
PYTHONUTF8=1 python main.py --ensembl-id ENSG00000133703
```

## Outputs
- `output/disease_associations.csv` — disease name + association score
- Console table of top disease associations

## Logic
1. POST GraphQL query to `https://api.platform.opentargets.org/api/v4/graphql`
2. Query: target associatedDiseases rows (disease name + score)
3. Parse response, build DataFrame
4. Sort by score descending, save CSV

## Key Concepts
- GraphQL API consumption
- Open Targets Platform disease-target associations
- POST requests with JSON body

## Verification Checklist
- [ ] `--help` works
- [ ] GraphQL query returns valid response
- [ ] CSV saved with disease name and score columns
- [ ] Console prints top associations

## Risks
- Open Targets API may change schema
- Rate limiting possible
