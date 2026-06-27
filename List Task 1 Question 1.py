# Initial Justice League list
justice_league = ["Superman", "Batman", "Wonder Woman",
                  "Flash", "Aquaman", "Green Lantern"]

# 1. Number of members
print("1. Number of members:", len(justice_league))
print(justice_league)

# 2. Add Batgirl and Nightwing
justice_league = justice_league + ["Batgirl", "Nightwing"]

print("\n2. After adding Batgirl and Nightwing:")
print(justice_league)

# 3. Move Wonder Woman to the beginning
justice_league = ["Wonder Woman"] + justice_league[:2] + justice_league[3:]

print("\n3. After moving Wonder Woman to the beginning:")
print(justice_league)

# 4. Place Green Lantern between Flash and Aquaman
justice_league = ["Wonder Woman", "Superman", "Batman",
                  "Flash", "Green Lantern", "Aquaman",
                  "Batgirl", "Nightwing"]

print("\n4. After separating Flash and Aquaman:")
print(justice_league)

# 5. Replace the list with new members
justice_league = ["Cyborg", "Shazam", "Hawkgirl",
                  "Martian Manhunter", "Green Arrow"]

print("\n5. New Justice League:")
print(justice_league)

# 6. Sort alphabetically
justice_league.sort()

print("\n6. After sorting alphabetically:")
print(justice_league)

print("\nNew Leader:", justice_league[0])