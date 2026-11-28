PROMPT_V1 = """
Explain the following programming concept:

{topic}
"""

PROMPT_V2 = """
You are a programming mentor.

Explain the following programming concept
to a beginner.

Use simple language.
Give one practical example.
Avoid unnecessary technical details.
Keep the answer concise.

Concept:
{topic}
"""

JUDGE_PROMPT = """
You are an AI evaluator.

Evaluate the response given below.

Question:
{question}

Response:
{response}

Evaluate the response on these dimensions:

1. Correctness
2. Relevance
3. Clarity
4. Instruction following

Give each dimension a score from 1 to 5.

Use the following scale:

1 = Very poor
2 = Poor
3 = Acceptable
4 = Good
5 = Excellent

Return a concise reason for your evaluation.
"""