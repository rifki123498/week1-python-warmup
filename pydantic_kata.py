from pydantic import BaseModel, Field

class DueDiligenceFinding(BaseModel):
    area: str = Field(min_length=2)
    finding: str = Field(min_length=10)
    risk_level: str = Field(pattern="^(Low|Medium|High)$")
    evidence: str = Field(min_length=5)
    financial_impact: float = Field(ge=0)
    recommendation: str = Field(min_length=10)

valid_finding = DueDiligenceFinding(
    area="Commercial",
    finding="The company has high revenue concentration from its largest customer.",
    risk_level="High",
    evidence="Largest customer contributes approximately 45% of total revenue.",
    financial_impact=500000,
    recommendation="Assess customer retention risk and review the underlying customer contract.",
)

print(valid_finding)

try:
    invalid_finding = DueDiligenceFinding(
        area="C",
        finding="Too short",
        risk_level="Critical",
        evidence="No",
        financial_impact=-100000,
        recommendation="Wait",
    )

    print(invalid_finding)

except Exception as error:
    print("\nInvalid payload rejected:")
    print(error)

class InvestmentAnalysis(BaseModel):
    company_name: str = Field(min_length=2)
    entry_valuation: float = Field(gt=0)
    investment_amount: float = Field(gt=0)
    expected_irr: float = Field(ge=0, le=100)
    expected_moic: float = Field(gt=0)
    key_thesis: str = Field(min_length=10)
    key_risk: str = Field(min_length=10)
    recommendation: str = Field(pattern="^(Invest|Watch|Reject)$")

valid_investment = InvestmentAnalysis(
    company_name="Nusantara Foods",
    entry_valuation=10000000,
    investment_amount=2500000,
    expected_irr=28,
    expected_moic=2.5,
    key_thesis="The company has strong market growth and attractive expansion potential.",
    key_risk="Execution risk remains high as the company expands into new cities.",
    recommendation="Invest",
)

print("\nValid investment analysis:")
print(valid_investment)

try:
    invalid_investment = InvestmentAnalysis(
        company_name="A",
        entry_valuation=-5000000,
        investment_amount=0,
        expected_irr=150,
        expected_moic=-1,
        key_thesis="Weak",
        key_risk="Low",
        recommendation="Maybe",
    )

    print(invalid_investment)

except Exception as error:
    print("\nInvalid investment analysis rejected:")
    print(error)

class BenchmarkingResult(BaseModel):
    metric: str = Field(min_length=2)
    target_value: float
    benchmark_value: float
    variance_percentage: float = Field(ge=-100, le=1000)
    assessment: str = Field(pattern="^(Above Benchmark|In Line|Below Benchmark)$")

valid_benchmark = BenchmarkingResult(
    metric="EBITDA Margin",
    target_value=18,
    benchmark_value=25,
    variance_percentage=-28,
    assessment="Below Benchmark",
)

print("\nValid benchmarking result:")
print(valid_benchmark)

try:
    invalid_benchmark = BenchmarkingResult(
        metric="A",
        target_value=18,
        benchmark_value=25,
        variance_percentage=-150,
        assessment="Very Bad",
    )

    print(invalid_benchmark)

except Exception as error:
    print("\nInvalid benchmarking result rejected:")
    print(error)
