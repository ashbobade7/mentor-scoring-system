# Ideation Document – Mentor Scoring System

## 1. Overview

The goal of this system is to evaluate how effectively mentors are helping their students using available data. The final score combines four key aspects: student progress, mentor responsiveness, engagement level, and feedback from mentees.

Instead of relying on a single metric, a combination of these factors is used to get a more balanced and realistic evaluation.

---

## 2. Responsiveness Function R(tavg)

The responsiveness score is defined as:

R = exp(-0.05 × tavg)

### Justification:

* An exponential decay function is used because response time has a non-linear impact.
* If a mentor replies quickly, the score remains close to 1.
* As response time increases, the score drops faster, which reflects real-world expectations.
* The function automatically stays between 0 and 1, so no extra scaling is needed.
* The constant (0.05) was chosen to ensure the decrease is noticeable but not too aggressive.

---

## 3. Weight Selection (w1, w2, w3, w4)

The final score is calculated as:

Score = 0.40 × P + 0.20 × R + 0.25 × E + 0.15 × F

### Justification:

* **Progress (0.40):**
  This is given the highest weight because the main goal of mentoring is to help students complete their milestones.

* **Engagement (0.25):**
  Active involvement through meetings, code reviews, and communication is important for guiding students effectively.

* **Responsiveness (0.20):**
  Timely replies are important, but slightly less critical than actual progress and engagement.

* **Feedback (0.15):**
  Student feedback is useful but can sometimes be biased, so it is given the lowest weight.

Overall, the weights are chosen to prioritize measurable performance while still considering student experience.

---

## 4. Handling Feedback Bias

Since feedback can sometimes be unreliable, a few steps are taken to make it more stable:

### 1. Default Handling:

* If no rating is available, a neutral rating of 4 is assigned so that mentors are not unfairly penalized.

### 2. Outlier Removal:

* Ratings that are too far from the average (mean ± 2 × standard deviation) are removed.
* This helps eliminate unusually high or low ratings that may not be fair.

### 3. Bayesian Smoothing:

The feedback score is adjusted using:

Adjusted Score = (n × average_rating + k × global_average) / (n + k)

where k = 5.

* This ensures that mentors with very few ratings don’t get extreme scores.
* The global average helps stabilize the values.

### 4. Normalization:

* The score is scaled to the range [0, 1] using:

  F = (F − 1) / 4

This keeps it consistent with other components.

---

## 5. Score Evolution

The score is updated using:

FinalScore = (1 − α) × PreviousScore + α × CurrentScore

where α = 0.6

### Justification:

* More importance is given to recent performance.
* Past performance is still considered, so the score does not change abruptly.
* In the implementation, the previous score is approximated using a slightly reduced version of the current score (random factor between 0.8 and 1.0) to simulate historical data.

---

## 6. Activity Decay

Inactive mentors are penalized using:

FinalScore = FinalScore × (1 − decay_rate)

where decay_rate = 0.1

### Justification:

* If a mentor has no meetings, messages, or code reviews, they are considered inactive.
* A 10% reduction ensures that inactive mentors gradually lose score.
* This encourages continuous participation.

---

## 7. Normalisation Across Mentors

Since mentors may have different numbers of students, normalization is necessary:

* Engagement is calculated per student:

  E = total engagement / number of students

* Log scaling is applied to message counts to prevent very high values from dominating.

* Min-max normalization is used to bring scores into a comparable range.

This ensures fairness across mentors with different workloads.

---

## 8. Assumptions

* Missing values for meetings, messages, and code reviews are treated as zero.
* Response time is measured in hours.
* Ratings are between 1 and 5.
* Each mentor can have multiple students.
* Interaction data is assumed to be accurate.
* If no rating is available, a neutral value is used.

---

## 9. Conclusion

This scoring system provides a balanced way to evaluate mentors by combining objective metrics with controlled feedback handling. It aims to be fair, interpretable, and adaptable to different mentoring scenarios.
