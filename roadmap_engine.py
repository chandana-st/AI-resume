def generate_30_day_roadmap(missing_skills):

    roadmap = {}
    week = 1
    day_counter = 1

    for skill in missing_skills:
        roadmap[f"Week {week} - {skill}"] = []

        for i in range(1, 6):  # 5 days per skill
            roadmap[f"Week {week} - {skill}"].append({
                "day": f"Day {day_counter}",
                "title": f"Learn {skill} - Level {i}",
                "video": f"https://www.youtube.com/results?search_query={skill}+tutorial",
                "docs": f"https://www.google.com/search?q={skill}+documentation",
                "practice": f"https://www.google.com/search?q={skill}+practice+problems",
                "task": f"Build small {skill} based exercise"
            })
            day_counter += 1

        week += 1

    return roadmap
