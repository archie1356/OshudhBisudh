# OshudhBishudh – A Bangla Voice Care Companion

**Technology should feel like family, not a test.**

OshudhBishudh is a voice-first medication management and elderly care companion designed for Bengali-speaking senior citizens. It bridges the gap between elderly parents managing daily prescriptions and family members living or working away from home.

Instead of relying on complicated smartphone interfaces, tiny text, and rigid medication alarms, OshudhBishudh allows seniors to interact with a warm, conversational Bangla voice assistant. Meanwhile, family members, caregivers, and doctors can monitor medication adherence, review reported symptoms, and receive safety alerts through a dedicated guardian dashboard.

Our goal is to make healthcare technology more accessible, conversational, and reassuring for the people who need it most.

## 📌 Project Overview

Millions of elderly individuals struggle with daily medication routines, particularly when prescriptions are handwritten, medicine names are unfamiliar, or multiple doses need to be managed throughout the day.

Traditional reminder applications often assume that users are comfortable reading small text, navigating menus, and remembering fixed alarm schedules.

OshudhBishudh takes a different approach.

It introduces a dual-interface experience:

- **Senior Voice Mode:** A hands-free, Bangla-speaking companion that guides elderly users through medication routines using natural conversations.
- **Guardian Dashboard:** A visual interface that allows family members and caregivers to configure prescriptions, monitor medication status, review symptoms, and manage emergency contacts.

## ✨ Key Features

### 1. One-Snap Prescription Setup
- Guardians can upload a photograph of a handwritten or printed prescription.
- A mock OCR pipeline extracts medicine information, dosage instructions, and meal-related schedules.
- Medicine descriptions include visual identifiers such as tablet colour, shape, and capsule type.
- Guardians can configure emergency contacts without requiring seniors to navigate any setup process.

### 2. Meal-Anchored Bangla Voice Assistant
- Conversational Cholit Bangla interactions instead of robotic, translated instructions.
- Medication reminders are connected to meal routines rather than relying exclusively on rigid clock-based alarms.
- Seniors can respond naturally using Bangla, regional variations, and everyday English medical terminology.
- Gentle voice prompts guide users through their medication routines.

**Example interaction:**

App: "Dadu, dupurer bhaat khawa hoyeche?"

Senior: "Hyan, hoyeche."

App: "Bhalo. Ebar khawar porer shada gol tablet-ta jol diye kheye nao."

### 3. Double-Dose Prevention
- Seniors can ask the assistant whether they have already taken a particular medicine.
- The system checks the medication activity log before providing an answer.
- Previously confirmed doses are communicated with their recorded time.
- Uncertain voice inputs never automatically update medication status.

### 4. Symptom Logging
- Seniors can report everyday health concerns through natural conversations.
- Symptoms such as dizziness and stomach pain are recorded.
- Guardians can review symptom reports through their dashboard.
- This creates a useful record for subsequent caregiver or doctor review.

### 5. Emergency Escalation
- Recognises predefined distress expressions, including chest pain and breathing difficulties.
- Repeated unanswered check-ins can trigger a safety alert.
- Guardian dashboards display an emergency escalation interface.
- The prototype simulates notifications and emergency calls to designated contacts.

### 6. Elder-Friendly Interface
- Minimalist Senior Mode with a large animated breathing circle.
- Colour-coded interaction states:
  - 🔵 Blue: Idle
  - 🟢 Green: Listening
  - 🟠 Amber: Speaking
  - 🔴 Red: Emergency alert
- Minimal reading and navigation requirements.
- Designed around accessibility for users with weak eyesight and limited smartphone experience.

## 🔄 How It Works

1. **Guardian Setup:** A family member uploads the prescription and configures medication schedules and emergency contacts.
2. **Meal Check-In:** The assistant initiates a gentle Bangla conversation around the user's meal routine.
3. **Medication Guidance:** Once the meal is confirmed, the assistant identifies the relevant medicines using their visual descriptions.
4. **Dose Confirmation:** The senior confirms medication intake through voice interaction.
5. **Activity Logging:** The guardian dashboard updates the medication status and records the confirmation time.
6. **Safety Monitoring:** Seniors can ask about previous doses or report symptoms. Distress indicators trigger the configured escalation workflow.

## 🧠 Intelligent Voice Handling

OshudhBishudh is designed to account for the communication challenges commonly experienced by elderly users.

The prototype considers:

- Regional Bangla accents and code-mixed speech.
- Phonetic variations in common medication-related words.
- Longer pauses and slower speaking patterns.
- Background household noise.
- Low-confidence speech recognition.
- Semantic intent classification for medication confirmation, dose checking, symptom reporting, and distress detection.

When an utterance is unclear, the assistant requests verbal confirmation rather than assuming that a medicine has been taken.

## 🛠️ Technology & Architecture

The project is designed around a full-stack architecture combining voice interaction, intelligent speech processing, prescription information extraction, medication tracking, and guardian-side monitoring.

**Core technology components:**

- **Voice Processing:** Wispr Flow integration for natural speech understanding.
- **Speech Interaction:** Bangla voice input and text-to-speech responses.
- **Prescription Processing:** OCR-based prescription extraction (prototype implementation).
- **Intelligent Processing:** Intent recognition, medication state management, and confidence-based confirmation.
- **Backend:** [Add backend technology]
- **Frontend:** [Add frontend technology]
- **Database:** [Add database technology]

*Note: Replace the technology placeholders with the actual technologies used in the implementation. Mock services and simulated workflows are identified as prototype components.*

## 📊 Expected Impact

OshudhBishudh aims to improve medication independence and provide greater peace of mind to families caring for elderly members remotely.

Our proposed 90-day pilot targets 500 senior–guardian pairs.

| Success Metric | Target |
|---|---:|
| Verified medication adherence | 85% or higher |
| Reduction in accidental double-dosing | 90% |
| Unassisted voice check-in completion | 80% or higher |
| Emergency alert delivery | Within 2 minutes |

These are proposed pilot targets, not experimentally validated results.

## ⚠️ Challenges & Safety Considerations

Voice-based healthcare systems must account for potential speech recognition errors, background noise, and regional dialect differences.

OshudhBishudh incorporates several safeguards:

- Low-confidence speech does not automatically confirm medication intake.
- Unclear responses trigger additional confirmation prompts.
- Repeated unsuccessful check-ins generate a guardian notification.
- Emergency escalation follows predefined distress rules.

**Important:** OshudhBishudh is an early-stage prototype and is not a replacement for professional medical advice, clinical monitoring, or emergency services. Its medication and emergency workflows require clinical validation before real-world deployment. The prototype's simulated emergency calls do not constitute actual emergency communication.

## 📑 Pitch Deck

**Project Presentation:** https://drive.google.com/file/d/1uxrR1jqdvPH13aKVavolQSm4ky4z_pvb/view?usp=sharing

## 🚀 Future Scope

- Integration with reliable Bangla speech recognition and text-to-speech services.
- Production-grade prescription OCR and medicine verification.
- Support for additional Bengali regional dialects.
- Integration with verified healthcare providers and emergency services.
- Secure cloud-based medication history and guardian synchronisation.
- Clinical testing and pilot deployment with elderly users and caregivers.
- Improved distress detection and escalation reliability.

## 👥 Our Vision

We believe elderly people should not have to learn complicated technology just to take care of themselves.

OshudhBishudh aims to make everyday healthcare more human through the language, conversations, and routines that elderly Bengali users are already comfortable with.

**Because caring for our parents should never depend on how well they can use a smartphone.**

---

*Built with the vision of making elderly healthcare more accessible, one conversation at a time.*
