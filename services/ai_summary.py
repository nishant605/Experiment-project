from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_ai_summary(metrics):

    prompt = f"""
You are a Senior Product Data Scientist.

Analyze the following A/B testing results.

Control Conversion Rate:
{metrics["control_rate"]:.2f}%

Treatment Conversion Rate:
{metrics["treatment_rate"]:.2f}%

Conversion Lift:
{metrics["lift"]:.2f}%

Z Statistic:
{metrics["z"]:.3f}

P-value:
{metrics["p"]:.6f}

Confidence Interval:
({metrics["ci_low"]:.6f},
{metrics["ci_high"]:.6f})

Power:
{metrics["power"]:.3f}

Effect Size:
{metrics["effect"]:.3f}

Generate:

1. Executive Summary
2. Business Interpretation
3. Statistical Interpretation
4. Recommendation
5. Risks
6. Next Steps

Use Markdown.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role":"system",
                "content":"You are an expert in experimentation and A/B testing."
            },
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content