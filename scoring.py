import pandas as pd
import numpy as np

mentors = pd.read_csv("mentors.csv")
students = pd.read_csv("students.csv")
interactions = pd.read_csv("interactions.csv")

def merge_data(mentors, students, interactions):
    # Each row: one mentor-student pair with milestone + interaction data
    df = interactions.merge(students, on="StudentID")
    df = df.merge(mentors[["MentorID", "Name"]], on="MentorID")
    return df

def progress_score(df):
    completed = df.groupby("MentorID")["MilestonesCompleted"].sum()
    total = df.groupby("MentorID")["TotalMilestones"].sum()
    total = total.replace(0, np.nan)
    P = completed / total
    P = P.clip(0, 1)
    P = P.fillna(0)
    return P

def responsiveness_score(df):
    grouped = df.groupby("MentorID")
    avg_rt = grouped["AvgResponseTime"].mean()
    R = np.exp(-0.05 * avg_rt)
    R = R.clip(0, 1)
    return R

def engagement_score(df):
    data = df.copy()
    data["Meetings"] = data["Meetings"].fillna(0)
    data["CodeReviews"] = data["CodeReviews"].fillna(0)
    data["Messages"] = data["Messages"].fillna(0)
    data["Messages"] = np.log1p(data["Messages"])
    data["Eng"] = (
        3 * data["Meetings"] +      
        2 * data["CodeReviews"] +  
        1 * data["Messages"]       
    )

    grouped = data.groupby("MentorID").agg({
        "Eng": "sum",
        "StudentID": "nunique"
    })
    E = grouped["Eng"] / (grouped["StudentID"] + 1e-9)

    if E.max() == E.min():
        E = pd.Series(0.5, index=E.index)
    else:
        E = (E - E.min()) / (E.max() - E.min())

    return E

def feedback_score(data, k=5):

    if "Rating" in data.columns:
        feedback = data[["MentorID", "StudentID", "Rating"]].dropna().copy()
        feedback = feedback.rename(columns={"Rating": "rating"})
    else:
        feedback = data[["MentorID", "StudentID"]].drop_duplicates().copy()
        feedback["rating"] = 4  # neutral rating

    mean = feedback["rating"].mean()
    std = feedback["rating"].std()

    if std > 0:
        feedback = feedback[
            (feedback["rating"] >= mean - 2 * std) &
            (feedback["rating"] <= mean + 2 * std)
        ]
    global_avg = feedback["rating"].mean()
    grouped = feedback.groupby("MentorID")
    F = grouped.apply(
    lambda mentor_data: (
        len(mentor_data) * mentor_data["rating"].mean() + k * global_avg
    ) / (len(mentor_data) + k)
    )
    F = (F - 1) / 4

    return F

def all_scores(df):
    W_P = 0.40
    W_R = 0.20
    W_E = 0.25
    W_F = 0.15

    P = progress_score(df)
    R = responsiveness_score(df)
    E = engagement_score(df)
    F = feedback_score(df)
    scores = pd.concat([P, R, E, F], axis=1)
    scores.columns = ["P", "R", "E", "F"]

    scores["CurrentScore"] = (
        W_P * scores["P"] +
        W_R * scores["R"] +
        W_E * scores["E"] +
        W_F * scores["F"]
    )

    return scores


def evolution(scores, alpha=0.6): 
    scores["PreviousScore"] = (scores["CurrentScore"] 
                               *np.random.uniform(0.8, 1.0, len(scores))) 
    scores["FinalScore"] = ( (1 - alpha) * scores["PreviousScore"] 
                            +alpha * scores["CurrentScore"] ) 
    return scores

def activity_decay(data, scores, decay_rate=0.1):
    activity = data.groupby("MentorID")[["Messages", "Meetings", "CodeReviews"]].sum()

    inactive = activity[
        (activity["Messages"] == 0) &
        (activity["Meetings"] == 0) &
        (activity["CodeReviews"] == 0)].index

    scores.loc[inactive, "FinalScore"] *= (1 - decay_rate)
    return scores

def final_scores(scores, mentors):

    scores = scores.reset_index()

    scores = scores.merge(mentors[["MentorID", "Name"]], on="MentorID")

    scores = scores.sort_values("FinalScore", ascending=False)

    scores["Rank"] = range(1, len(scores) + 1)

    final_output = scores[["MentorID", "Name", "FinalScore", "Rank"]]

    return final_output

df = merge_data(mentors, students, interactions)
scores = all_scores(df)
scores = evolution(scores, alpha=0.6)
scores = activity_decay(df, scores, decay_rate=0.1)
final_output = final_scores(scores, mentors)
final_output.to_csv("mentor_scores.csv", index=False)
print("File saved: mentor_scores.csv")
print(final_output.head(10).to_string())