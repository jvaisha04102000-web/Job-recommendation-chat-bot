import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# LOAD DATASET
jobs = pd.read_csv("jobs.csv")

def get_bot_response(user_message):

    user_message = user_message.lower()

    # INTERVIEW QUESTIONS
    if "interview" in user_message:

        return """
        <b>Data Analyst Interview Questions:</b><br><br>

        • What is SQL JOIN?<br>
        • Difference between WHERE and HAVING?<br>
        • Explain Pandas.<br>
        • What is Power BI?<br>
        • Explain data cleaning.<br>
        • Difference between supervised and unsupervised learning?<br>
        """

    # USER TEMP DATA
    temp_df = pd.DataFrame({
        'job_title': ['User'],
        'skills': [user_message],
    })

    # COMBINE DATA
    new_df = pd.concat([jobs, temp_df], ignore_index=True)

    # VECTORIZE
    cv = CountVectorizer()

    matrix = cv.fit_transform(new_df['skills'])

    # SIMILARITY
    similarity = cosine_similarity(matrix)

    user_index = len(new_df) - 1

    scores = list(enumerate(similarity[user_index]))

    sorted_scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []

    # TOP 5 JOBS
    for i in sorted_scores[1:6]:

        job_title = new_df.iloc[i[0]]['job_title']

        score = round(i[1] * 100, 2)

        recommendations.append(
            f"{job_title} ({score}% Match)"
        )

    # RESPONSE
    reply = "Recommended Jobs:<br><br>"

    for job in recommendations:
        reply += f"• {job}<br>"

    return reply