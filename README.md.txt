# Clara AI Automation Assignment

## Overview

This project builds an automation pipeline that converts call transcripts into structured data and AI voice agent configurations.

The system processes:

1. Demo calls
2. Onboarding calls

It generates agent configurations and updates them when new onboarding information is received.

---

## Pipeline A (Demo Call)

Input:
Demo transcript

Process:
Extract business details from transcript.

Output:
memo_v1.json
agent_v1.json

---

## Pipeline B (Onboarding)

Input:
Onboarding transcript

Process:
Update existing account memo and regenerate agent configuration.

Output:
memo_v2.json
agent_v2.json

---

## Folder Structure

clara-assignment
scripts → Python scripts
transcripts → input call transcripts
outputs → generated agent configurations
changelog → version change records

---

## How to Run

Run extraction script:

python extract_data.py

Generate agent:

python generate_agent.py

Update agent using onboarding data:

python update_agent.py