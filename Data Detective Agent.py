import pandas as pd

# ============================================================
# LOAD DATA
# ============================================================

data = pd.read_csv("data.csv")


# ============================================================
# AGENT MENU LOOP
# ============================================================

while True:

    print("\n" + "=" * 50)
    print("🤖 DATA DETECTIVE AGENT v0.2")
    print("=" * 50)

    print("1. Count people")
    print("2. Find average score")
    print("3. Find top scorer")
    print("4. Filter students with score above 80")
    print("5. Quit")

    choice = input("\nEnter your choice (1-5): ")


    # ========================================================
    # OPTION 1: COUNT
    # ========================================================

    if choice == "1":

        count = len(data)

        print(f"\nThe dataset contains {count} people.")


    # ========================================================
    # OPTION 2: AVERAGE
    # ========================================================

    elif choice == "2":

        average = data["score"].mean()

        print(f"\nThe average score of all people is {average:.2f}.")


    # ========================================================
    # OPTION 3: TOP SCORER
    # ========================================================

    elif choice == "3":

        top = data["score"].idxmax()

        name = data.loc[top, "name"]
        score = data.loc[top, "score"]

        print(f"\nThe top scorer is {name} with a score of {score}.")


    # ========================================================
    # OPTION 4: FILTER
    # ========================================================

    elif choice == "4":

        high = data[data["score"] > 80]

        print("\nThese people scored above 80:")

        print(high)

        print(f"\nA total of {len(high)} people scored above 80.")


    # ========================================================
    # OPTION 5: QUIT
    # ========================================================

    elif choice == "5":

        print("\nThank you for using the Data Detective Agent! 👋")
        print("The agent is shutting down...")

        break


    # ========================================================
    # INVALID CHOICE
    # ========================================================

    else:

        print("\n❌ Invalid choice. Please enter a number from 1 to 5.")