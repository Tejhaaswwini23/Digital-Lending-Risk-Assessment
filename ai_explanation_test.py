from google import genai

client = genai.Client()

borrowers = [
    {
        "risk_score": 15,
        "risk_category": "Low Risk",
        "risk_factors": "No major risk factors identified"
    },
    {
        "risk_score": 50,
        "risk_category": "Medium Risk",
        "risk_factors": "Elevated interest rate"
    },
    {
        "risk_score": 100,
        "risk_category": "High Risk",
        "risk_factors": "Higher-risk loan grade, Previous default history, Very high loan-to-income burden, High interest rate"
    }
]

for i, borrower in enumerate(borrowers, 1):

    prompt = f"""
You are explaining a credit risk assessment to a lender.

Borrower risk score: {borrower["risk_score"]}/100
Risk category: {borrower["risk_category"]}
Risk factors: {borrower["risk_factors"]}

Explain in 2 simple sentences why this borrower received this risk category.
Do not make a loan approval or rejection decision.
"""

    interaction = client.interactions.create(
        model="gemini-3.8-flash",
        input=prompt
    )

    print("\nBorrower", i)
    print("Risk Score:", borrower["risk_score"])
    print("Risk Category:", borrower["risk_category"])
    print("AI Explanation:")
    print(interaction.output_text)