questions = [
    "Siapakah istri Leon S Kennedy?",
    "Siapa nama asli dari istri Leon S Kennedy?",
    "Apakah istri Leon S Kenedy masuk dalam salah satu game Resident Evil?",
    "Di tahun berapa mereka menikah?"
]

answers = [
    "Kei",
    "Keisha Athaya",
    "Tidak",
    "2020"
]


# print(questions[0])

# for question in questions:
#     print(question)

index = 0
score = 0

while index < len(questions):
    print()
    print("Questions", index + 1)
    print(questions[index])

# answer = "Kei"
# correct_answer = "Kei"

# if answer == correct_answer:
#     score = score + 1

    answer = input("Your answer : ")

    if answer.lower() == answers[index].lower():
        print("Anjay bener lu! GG sih")
        score = score + 1
    else:
        print("Yaela gitu aja lu gatau")

    print("Score : ", score, "/", index + 1)
    index = index + 1
    

print()
print("All Done!")
print("Final Score : ", score, "/", len(questions))
