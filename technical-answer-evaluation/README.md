# Technical AI Answer Evaluation: Networking Fundamentals

## Overview
A practice evaluation project focused on checking AI-generated explanations of beginner networking topics. The examples use public, foundational concepts such as IP addresses, DNS, routers, switches, TCP and UDP.

## Why this project
Technical answers can sound convincing while containing subtle errors. This project applies a consistent rubric to identify inaccuracies, missing context, unclear explanations and unsafe troubleshooting advice.

## Evaluation dimensions
- Technical accuracy
- Relevance to the question
- Completeness
- Beginner-friendly clarity
- Instruction following
- Safety of recommended actions

## Files
- `networking_test_cases.csv`: question set and expected facts to verify
- `review_template.md`: repeatable reviewer template and escalation rules

## How to complete the evaluation
1. Run each question through an AI assistant.
2. Save the exact output, model name if shown, and date.
3. Check each factual claim against reliable networking references.
4. Score the answer using the review template.
5. Record a concise evidence-based reason for every issue.
6. Do not treat an answer as correct merely because it is confident or well written.

## Scope and limitations
This is a self-directed practice project. The CSV contains test questions and verification points, not fabricated model outputs or claimed performance results. Complete and document actual runs before reporting scores or findings.
