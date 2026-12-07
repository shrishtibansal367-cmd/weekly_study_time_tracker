
import pandas as pd
import matplotlib.pyplot as plt

# Sample study sessions

sessions = [
    [1, "Python", 45],
    [1, "Maths", 30],
    [2, "Python", 60],
    [2, "Physics", 40],
    [3, "Maths", 50],
    [3, "Python", 35],
    [4, "Physics", 45],
    [5, "Python", 60],
    [6, "Maths", 40],
    [7, "Physics", 30]
]

# Create DataFrame

df = pd.DataFrame(
    sessions,
    columns=["Day", "Subject", "Minutes"]
)

print(df)



# Function to add a new study session

def add_session():
    global df

    day = int(input("Enter day (1-7): "))
    subject = input("Enter subject: ")
    minutes = int(input("Enter study minutes: "))

    if 1 <= day <= 7 and minutes > 0 and subject.strip():

        new_session = pd.DataFrame(
            [[day, subject, minutes]],
            columns=["Day", "Subject", "Minutes"]
        )

        df = pd.concat([df, new_session], ignore_index=True)

        print("Session added successfully!")

    else:
        print("Invalid input!")
# Function to view all sessions

def view_sessions():
    print("\nAll Study Sessions:")
    print(df)

# Function to show weekly summary

def weekly_summary():

    print("\nStudy Time by Subject:")

    subject_summary = df.groupby("Subject")["Minutes"].sum()
    print(subject_summary)

    print("\nStudy Time by Day:")

    day_summary = df.groupby("Day")["Minutes"].sum()
    print(day_summary)

    print("\nTotal Weekly Study Time:")

    print(df["Minutes"].sum(), "minutes")

# Function to display charts


def display_charts():
    # Bar Graph - Study Time by Subject
    subject_data = df.groupby("Subject")["Minutes"].sum()

    subject_data.plot(kind="bar")
    plt.title("Study Time by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Minutes")
    plt.show()

    # Line Chart - Study Time by Day
    day_data = df.groupby("Day")["Minutes"].sum()

    day_data.plot(kind="line", marker="o")
    plt.title("Study Time by Day")
    plt.xlabel("Day")
    plt.ylabel("Minutes")
    plt.xticks(range(1, 8))
    plt.grid(True)
    plt.show()

# Main Menu

while True:

    print("\n===== WEEKLY STUDY TIME TRACKER =====")
    print("1. Add Study Session")
    print("2. View All Sessions")
    print("3. Show Weekly Summary")
    print("4. Display Charts")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_session()

    elif choice == "2":
        view_sessions()

    elif choice == "3":
        weekly_summary()

    elif choice == "4":
        display_charts()

    elif choice == "5":
        print("Thank you for using Study Tracker!")
        break

    else:
        print("Invalid choice! Try again.")

