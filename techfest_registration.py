# title

print("Welcome To The SMIT TechFest")
print("Event Organized By AJ Stephen Rosillo of APPDAET FTCS1")
print("=======================================================")

while True:
    Participants = input("Please Enter Number Of Participants : ")

    if not Participants.isdigit():
        print("please enter a valid number")
        continue

    Participants = int(Participants)

    if Participants <= 0:
        print("Number Range Must Not Equal Or Be less than 0")
        continue

    break
print("===================================================")

NameList = []
TrackList = []

for i in range(Participants):
    print(f"Participant {i+1}")
    NameList.append(input(f"Please Enter Name For Participant : "))
    TrackList.append(input(f"Please Enter Track For Participant : "))
    print()

print("==== Registered Participants ====")
print()
for i in range(len(NameList)):
    print(f"{NameList[i]} - {TrackList[i]}")