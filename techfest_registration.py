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
    NameList.append(input(f"Please Enter Name For Participant : ").strip().title())
    TrackList.append(input(f"Please Enter Track For Participant : ").upper().strip().title())
    print()

print("==== Registered Participants ====")
for i in range(len(NameList)):
    print(f"{NameList[i]} - {TrackList[i]}")

print()

Track_Lists = set(TrackList)

print("==== Tracks Offered In This Event ====")

if len(Track_Lists) < 2:
    print("Not Enough Variety Of Tracks")
else:
    print("Offered Tracks : ")
    for wat in Track_Lists:
        print(f"- {wat}")

print()

print("==== List of Possible Duplicates ===")

duplicates = set()
for name in NameList:
    if NameList.count(name) > 1:
        duplicates.add(name)

if len(duplicates) > 0:
    for name in duplicates:
        print(f"- {name}")
else:
    print("No Duplicates")

print()
print("==== Summary Report (Participants Each Track) ===")

track_count = {}

for track in TrackList:
    if track in track_count:
        track_count[track] += 1
    else:
        track_count[track] = 1

for track, count in track_count.items():
    print(f"{track}: {count}")


