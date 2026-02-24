# Hibbs Institute — Interview Prep Tool

An interactive, single-file web app for preparing for media interviews. Built for the **Hibbs Institute for Business & Economic Research** at **The University of Texas at Tyler**.

![Screenshot](https://img.shields.io/badge/Status-Active-brightgreen) ![License](https://img.shields.io/badge/License-MIT-blue)

## Features

- **📝 Speaker Notes** — Organized talking points with key stats highlighted, transitions, and source citations
- **🎤 Practice Mode** — Timed flashcard-style Q&A to rehearse answers out loud (with color-coded timer feedback)
- **📊 Quick Stats** — One-page cheat sheet with all numbers, sound bites, and source references
- **📱 Mobile-ready** — Works on phone, tablet, and desktop — no internet required
- **🎨 UT Tyler branded** — Official university colors and Hibbs Institute logo

## Current Interview

**Topic:** Childcare Costs, Access & Affordability in East Texas  
**Date:** February 25, 2026  
**Format:** TV interview for general audience

## How to Use

1. Open `interview-prep.html` in any web browser
2. Toggle between the three modes using the buttons in the header
3. In Practice Mode, use the timer to target 60–90 second answers

## How to Create a New Interview Prep

1. Open `generate_interview_prep.py`
2. Edit the data sections at the top of the file:
   - `INTERVIEW_CONFIG` — title, date, format
   - `STATS_BANNER` — key headline stats
   - `TOPIC_CARDS` — speaker notes for each talking point
   - `PRACTICE_QUESTIONS` — practice Q&A pairs
   - `CHEATSHEET_CARDS` — quick reference cards
   - `ON_CAMERA_TIPS` — on-camera reminders
3. Run: `python generate_interview_prep.py`
4. A fresh `interview-prep.html` is generated with your new content

## Tech

- Pure HTML/CSS/JavaScript — zero dependencies
- Logo embedded as base64 — fully offline
- Single file output — easy to share via email, Slack, or host on GitHub Pages

## Author

**Cecilia Cuellar, Ph.D.** — Economist | Research Analyst  
[Hibbs Institute for Business & Economic Research](https://www.uttyler.edu/hibbs/) — The University of Texas at Tyler
