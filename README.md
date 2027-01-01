# HK Medical Plan Benefit & Loss Ratio Simulator

An interactive, browser-based portfolio simulator using 1,000 simulated annual member claim histories. Adjust the deductible, member co-insurance, annual benefit limit, or premium rate multiplier to see the portfolio KPIs, cost split, and distribution of annual insurer-paid claims per member update.

## Run locally

The page fetches its data file, so serve the project over HTTP rather than opening `index.html` directly as a `file://` URL:

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Publish with GitHub Pages

Push `index.html`, `hk_medical_claims_1000.json`, and this README to your GitHub repository. In the repository settings, enable GitHub Pages for the branch and folder containing those files (typically the root of the `main` branch). Open the published site and check that the data loads and the controls update the KPIs and both charts.

The JSON is loaded with a relative URL, so it must remain alongside `index.html` (or the fetch path must be adjusted if the files are moved). Chart.js is loaded from jsDelivr; no API key is required. The published page needs internet access to retrieve that library.

## Model and interpretation

- The included data is generated locally by `generate_claims.py` with NumPy's random seed set to 42. It is simulated, illustrative data—not actual member or insurer experience.
- The generator assigns member age, gender, chronic-condition status, plan tier, and annual premium, then simulates outpatient and inpatient claim counts and billed amounts. Premiums are based on plan-tier base rates and an age factor.
- The deductible is applied to each member's claims in the order listed in their annual history, resetting for each member. Co-insurance is applied to the remaining bill. The insurer's share is capped by the member's remaining annual benefit limit; amounts not paid by the insurer count as member out-of-pocket cost.
- The premium control multiplies each member's generated annual premium; it is a rate multiplier, not a direct premium amount.
- Net loss ratio is total insurer-paid claims divided by total earned premium. The distribution chart counts members by annual insurer-paid amount in HK$10,000 bands, with amounts above HK$100,000 grouped in the final band.
- This is a simplified educational illustration. It does not model policy wording details, claim expenses, reinsurance, reserves, taxes, investment income, or regulatory pricing requirements.
