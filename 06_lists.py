# Python Lists - Beginner Practice

skills = ["Python", "Machine Learning", "Artificial Intelligence", "SQL"]

print("My Skills:")
print(skills)

print("\nFirst Skill:")
print(skills[0])

print("\nTotal Skills:")
print(len(skills))

print("\nAdding a New Skill:")
skills.append("Deep Learning")
print(skills)

print("\nAll Skills:")
for skill in skills:
    print("-", skill)