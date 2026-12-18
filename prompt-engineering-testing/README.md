# Prompt Engineering and Testing

## Project overview
This practice project demonstrates how to write, test, and improve prompts so that an AI assistant gives clearer and more useful responses.

## Goal
Create a prompt that asks an AI assistant to explain a technical topic in plain English, then improve it by adding clear instructions and a required format.

## Test task
Explain what an IP address is to a beginner who has never studied networking.

## Prompt A — basic prompt
"Explain IP addresses."

## Prompt B — improved prompt
"You are a patient IT tutor. Explain what an IP address is to a beginner with no networking experience. Use plain English, no more than 120 words, include one everyday analogy, and finish with one short example. Do not use unexplained technical terms."

## What to compare
Review the responses against:
- Accuracy: Is the explanation technically correct?
- Audience fit: Is it suitable for a beginner?
- Clarity: Is the wording easy to understand?
- Instruction following: Does it stay within 120 words, include an analogy and finish with an example?
- Completeness: Does it explain the basic purpose of an IP address?

## Files
- `test_cases.csv`: repeatable prompt test cases
- `prompt_comparison.md`: review template and example observations

## How to extend this project
Run both prompts in an AI assistant, paste the actual outputs into your own test record, and score them using the criteria above. Keep the date and model name if available. Do not claim results until you have performed the test.

## Limitations
The prompts and test cases are practice materials. This repository does not claim that a specific model was tested or that a measured improvement has been achieved.
