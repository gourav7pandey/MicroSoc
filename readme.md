# MicroSOC — Agentic AI-Powered Security Operations Center

## Overview
MicroSOC is a prototype security operations dashboard that uses a machine-learning
model to classify network records as BENIGN or ATTACK. It provides a FastAPI
backend, a browser dashboard, and a simulated human-approved response workflow.

## Features
- Binary attack/benign classification using a trained Random Forest model
- FastAPI prediction endpoint
- Demo endpoint for sample predictions
- Dashboard displaying actual and predicted labels
- Human-in-the-loop simulated response approval
- Browser-side audit log for the demo

## Architecture
Dataset → Feature Processing → Random Forest Model → FastAPI → Dashboard
                                                     → Simulated Approval → Audit Log

## Model Evaluation
The current held-out test evaluation reported approximately 94.15% accuracy.
The 10-record dashboard demo is a small demonstration sample, not the overall
model evaluation.

## Run Locally
Start the backend from the project root:

```bash
python -m uvicorn backend.main:app --reload

Save with **Ctrl + S**.

## Step 6 — Screenshots save karo (10 min)

Submission ke liye ye 3 screenshots lo:

1. Dashboard with predictions table.
2. Dashboard after simulated approval, with audit entry visible.
3. Browser page showing `/demo-predict` JSON result.

Agar screenshots lene hain: **Win + Shift + S**, area select karo, phir save kar do.

## Step 7 — Final check

README mein jo run instructions hain, unhe ek baar follow karke verify karo. Dono terminals chal rahe hon, dashboard load ho, aur approval log dikhe.

**Ab pehle Step 3 karo:** approval click karne par audit log entry aa rahi hai? Agar haan, README aur screenshots complete karo; phir main tumhe final presentation script aur resume bullet points dunga.