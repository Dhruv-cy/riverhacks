# 🌊 riverhacks.com · AI Cyber Defense RL Environment

## Project Overview
This repository contains a specialized Mini-RL Environment built for the **Meta OpenEnv Hackathon**. The project, **riverhacks.com**, simulates a high-stakes Cybersecurity Command Center where an AI agent must learn to defend enterprise infrastructure against various attack vectors.

## Environment Details
The environment is built using **Gradio** for the interface and Python for the underlying simulation logic.

### 1. The Task
The AI agent is presented with real-time security logs and "Attack Simulations." The goal is to select the correct defensive action (e.g., Lockdown, Forensics, or Threat Intelligence) based on the type of threat detected.

### 2. Attack Scenarios
The environment simulates:
* **DDoS Attacks:** Requires rate-limiting and geo-blocking.
* **Ransomware:** Requires immediate host isolation.
* **SSH Brute Force:** Requires IP blocking and MFA enforcement.

### 3. Reward Logic (RL Feedback)
The agent receives feedback based on its decision-making speed and accuracy:
* **Positive Reward (+10):** Successfully identifying a threat and triggering the "Emergency Lockdown" during a critical breach.
* **Negative Penalty (-5):** Choosing a low-impact forensic scan during an active high-volume DDoS attack.
* **Critical Failure (-20):** Failing to respond to a Ransomware encryption event.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Run the environment: `python app.py`
3. The dashboard will be accessible at `http://127.0.0.1:7860`

## Meta OpenEnv Specification
This project is designed to be a sandbox for training security agents to handle automated incident response, moving beyond simple static scripts into dynamic, AI-driven cyber defense.