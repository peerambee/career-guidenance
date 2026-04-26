from django.shortcuts import render

def home(request):
    results = []

    if request.method == 'POST':
        skills = request.POST.getlist('skills')
        interest = request.POST.get('interest')

        # ✅ Correct handling
        if not skills:
            skills = []

        careers = {
            "Data Scientist": {
                "skills": ["Python"],
                "interest": "AI",
                "roadmap": ["Learn Python", "Learn ML", "Build Projects"]
            },
            "Web Developer": {
                "skills": ["HTML", "JavaScript"],
                "interest": "Web Development",
                "roadmap": ["Learn HTML", "Learn JS", "Learn Django"]
            },
            "Cybersecurity Analyst": {
                "skills": [],
                "interest": "Cybersecurity",
                "roadmap": ["Learn Networking", "Learn Linux"]
            }
        }

        scores = {}

        for c in careers:
            required_skills = careers[c]["skills"]

            # ✅ Skill Score (Normalized)
            if required_skills:
                matched = sum(1 for skill in required_skills if skill in skills)
                skill_score = (matched / len(required_skills)) * 5
            else:
                skill_score = 0

            # ✅ Interest Score
            interest_score = 5 if interest == careers[c]["interest"] else 0

            # ✅ Final Score (out of 10)
            total_score = skill_score + interest_score

            scores[c] = round(total_score, 2)

        # 🔥 Sort careers
        sorted_careers = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        top_careers = sorted_careers[:3]

        for career_name, score in top_careers:
            required_skills = careers[career_name]["skills"]

            missing = [skill for skill in required_skills if skill not in skills]

            # ✅ Confidence %
            confidence = int((score / 10) * 100)

            results.append({
                "name": career_name,
                "score": score,
                "confidence": confidence,
                "missing_skills": missing,
                "roadmap": careers[career_name]["roadmap"]
            })

    return render(request, 'home.html', {'results': results})