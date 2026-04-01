# Mentor Scoring System

## Overview

This project evaluates mentor performance using student progress and interaction data. It reads data from CSV files and generates a ranked list of mentors based on a computed score.

## Project Structure

mentor scoring system/

* mentors.csv
* students.csv
* interactions.csv
* scoring.py
* requirements.txt
* mentor_scores.csv (output file)
* README.md

## Setup Instructions

Install required libraries:
pip install -r requirements.txt

## How to Run

Run the Python script:
python scoring.py
## Input Files

The system uses three CSV files:

### mentors.csv

Information about mentors:

* MentorID – Unique mentor identifier
* Name – Mentor name
* Domain – Mentor expertise (ML, Web, Systems, CP, etc.)
* Projects – List of project IDs mentored

### students.csv

Information about mentees:

* StudentID – Unique student identifier
* Name – Student name
* ProjectID – Project the student is working on
* MilestonesCompleted – Number of completed milestones
* TotalMilestones – Total milestones assigned

### interactions.csv

Mentor–student interaction data:

* MentorID – Mentor identifier
* StudentID – Student identifier
* Meetings – Number of meetings held
* CodeReviews – Number of code reviews conducted
* Messages – Number of discussion messages exchanged
* AvgResponseTime – Average mentor response time (hours)

## Scoring Method

The final score is computed using:

* Progress (milestone completion)
* Responsiveness (response time)
* Engagement (meetings, reviews, messages)
* Feedback (student ratings)

## Output

The program generates:

mentor_scores.csv

It contains:

* MentorID
* Name
* FinalScore
* Rank

Mentors are sorted in descending order.

---


