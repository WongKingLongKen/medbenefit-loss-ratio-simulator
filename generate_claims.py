import json
import numpy as np

np.random.seed(42)
NUM_MEMBERS = 1000

members = []

for member_id in range(1, NUM_MEMBERS+1):
    age = int(np.random.choice(range(18,101), p=np.array([
        1.5 if a < 35 else (2.0 if a < 55 else 1.2) for a in range(18, 101)
    ]) / sum([1.5 if a < 35 else (2.0 if a < 55 else 1.2) for a in range(18, 101)])))

    gender = np.random.choice(["M", "F"])
    has_chronic = bool(np.random.binomial(1, min(0.05 + (age - 18) * 0.008, 0.55)))

    plan_tier = np.random.choice(["Basic", "Standard", "Comprehensive"], p=[0.4, 0.45, 0.15])
    age_factor = 1 + max(0, (age - 25) * 0.025) # Unlike a straight line, real Hong Kong medical premiums grow exponentially (roughly 3%–5% per year in middle age and accelerating past age 60)
    base_prem = {"Basic": 3600, "Standard": 6800, "Comprehensive": 14500}[plan_tier]
    annual_premium = round(base_prem * age_factor, 2)

    expected_op_visits = (1.8 + (age - 18) * 0.04) * (1.7 if has_chronic else 1.0)
    # Negative Binomial parameterization (r = dispersion, p = success prob)
    r_op = 1.5 # outpatient 
    p_op = r_op / (r_op + expected_op_visits) # mu = r(1-p)/p
    num_op_claims = int(np.random.negative_binomial(r_op, p_op))

    expected_ip_visits = (0.04 + (age - 18) * 0.002) * (1.8 if has_chronic else 1.0)
    num_ip_claims = int(np.random.poisson(expected_ip_visits))

    claims = []

    for _ in range(num_op_claims):
        is_specialist = np.random.rand() < (0.35 if has_chronic else 0.20)
        if is_specialist:
            amount = float(np.random.lognormal(mean=7.5, sigma=0.45))
            claim_type = "Specialist"
        else:
            amount = float(np.random.lognormal(mean=6.3, sigma=0.35))
            claim_type = "Outpatient_GP"
            
        claims.append({
            "type": claim_type,
            "month": int(np.random.randint(1, 13)),
            "billed_amount": round(amount, 2)
        })

    for _ in range(num_ip_claims):
        # Private hospital stay / surgery in HK
        amount = float(np.random.lognormal(mean=10.6, sigma=0.75))
        claims.append({
            "type": "Inpatient",
            "month": int(np.random.randint(1, 13)),
            "billed_amount": round(amount, 2)
        })

    claims.sort(key=lambda x: x["month"])

    members.append({
        "member_id": f"MBR-{member_id:04d}",
        "age": age,
        "gender": gender,
        "has_chronic": has_chronic,
        "plan_tier": plan_tier,
        "annual_premium": annual_premium,
        "total_billed": round(sum(c["billed_amount"] for c in claims), 2),
        "claims": claims
    })

with open("hk_medical_claims_1000.json", "w") as f:
    json.dump(members, f, indent=2)

print(f"Exported {len(members)} members. Total Portfolio Premium: HK${sum(m['annual_premium'] for m in members):,.2f}")
print(f"Total Billed Claims: HK${sum(m['total_billed'] for m in members):,.2f}")