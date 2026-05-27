# Automated IAM Identity Lifecycle Engine (Microsoft Entra ID)

An automated Identity and Access Management (IAM) lifecycle synchronization engine built in Python utilizing the Microsoft Graph SDK. This project simulates an enterprise Joiner-Leaver automation pipeline, synchronizing identity state flags from an authoritative HR database directly into a live cloud directory environment.

## 🚀 Architectural Overview

This automation framework implements a core Zero-Trust security model by removing manual administrative overhead from user provisioning and deprovisioning loops. 

* **The Problem:** Manual onboarding and offboarding creates stale accounts, configuration drifting, and human errors, expanding a company's external attack surface.
* **The Solution:** An automated logic engine that enforces directory integrity checks, maps data objects asynchronously, and rapidly mitigates orphan account risks.

## 🛠️ Tech Stack & Dependencies
* **Core Language:** Python 3.x
* **Cloud API Layer:** Microsoft Graph Python SDK (`msgraph`)
* **Identity & Authentication:** Azure Identity SDK (`azure-identity`)
* **Environment Configuration:** `python-dotenv`
* **Data Layer:** Local Structured JSON (Simulating HRIS inputs like Workday/ADP)

## 📁 Repository Structure
```text
├── .env.example            # Deployment template for tenant configurations
├── employees.json          # Authoritative HR source data (Joiners/Leavers)
├── sync_identities.py      # Core lifecycle processing logic engine
└── README.md               # System documentation
# entra-lifecycle-automation
