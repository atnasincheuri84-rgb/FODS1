sub = list()
marks = list()

print("Enter your all six subjects along with their marks!")

for i in range(1, 7) :
    temp_sub = input(f"Enter subject no {i} : ")
    temp_marks = int(input(f"{temp_sub} marks : "))

    sub.append(temp_sub)
    marks.append(temp_marks)

    total = sum(marks)
    avg = round(sum(marks)/len(sub), 4)
    percentage = round((sum(marks)/(len(sub) * 100)) * 100, 4)

if percentage >= 80 :
    grade = "Distinction"
elif percentage >= 70 and percentage < 80 :
    grade = "First Division"
elif percentage >= 55 and percentage < 70 :
    grade = "Second Division"
elif percentage >= 45 and percentage < 55 :
    grade = "Third Division"
elif percentage < 45: 
    grade = "Failed"
else : 
    grade = "Invalid entry!"

for i in range(len(sub)) :
    print(f"{sub[i]} : {marks[i]}")

print("\n",
          f"Total : {total}\n",
          f"Average score : {avg}\n",
          f"Scored percentage : {percentage}%\n",
          f"Based on the provided data your score division : {grade}")