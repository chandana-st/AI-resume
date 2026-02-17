def generate_roadmap(missing_skills):

    roadmap = {}

    skill_resources = {
        "Python": [
            {
                "title": "Python Full Course - YouTube",
                "url": "https://www.youtube.com/watch?v=_uQrJ0TkZlc"
            },
            {
                "title": "Python Official Documentation",
                "url": "https://docs.python.org/3/"
            }
        ],
        "SQL": [
            {
                "title": "SQL Tutorial - W3Schools",
                "url": "https://www.w3schools.com/sql/"
            },
            {
                "title": "SQL Practice - HackerRank",
                "url": "https://www.hackerrank.com/domains/sql"
            }
        ],
        "Machine Learning": [
            {
                "title": "Machine Learning - Andrew Ng",
                "url": "https://www.coursera.org/learn/machine-learning"
            },
            {
                "title": "Scikit-Learn Documentation",
                "url": "https://scikit-learn.org/stable/"
            }
        ]
    }

    week = 1

    for skill in missing_skills:
        roadmap[f"Week {week} - {skill}"] = []

        if skill in skill_resources:
            day = 1
            for resource in skill_resources[skill]:
                roadmap[f"Week {week} - {skill}"].append({
                    "day": f"Day {day}",
                    "title": resource["title"],
                    "url": resource["url"]
                })
                day += 1

        week += 1

    return roadmap
