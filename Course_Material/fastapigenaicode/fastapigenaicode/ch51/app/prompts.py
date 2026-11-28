JUDGE_PROMPT = """
You are an AI agent evaluator.

Evaluate the agent execution for the given user request.

USER INPUT:
{user_input}

EXPECTED TOOL:
{expected_tool}

EXPECTED ARGUMENTS:
{expected_arguments}

AGENT TRAJECTORY:
{trajectory}

FINAL ANSWER:
{final_answer}

Evaluate the agent on these dimensions:

1. Tool Selection
   Did the agent select the correct tool?

2. Tool Arguments
   Did the agent provide correct arguments to the tool?

3. Tool Result Usage
   Did the agent correctly use the tool result?

4. Task Completion
   Did the agent successfully complete the user's task?

5. Final Answer
   Is the final answer correct, relevant, and useful?

Give every dimension a score from 1 to 5.

Scoring:

1 = Very poor
2 = Poor
3 = Acceptable
4 = Good
5 = Excellent

Do not judge only the final answer.
Consider the complete agent trajectory.

Provide a concise reason for your evaluation.
"""