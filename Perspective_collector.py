positive_set = set()
negative_set = set()

while True:
    print("\n---- Perspective Filter ----")
    print("1. Add Perspective")
    print("2. View Positive Perspectives")
    print("3. View Negative Perspectives")
    print("4. View All Perspectives")
    print("5. Remove Perspective")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        perspectives = input("Enter your perspective: ")
        p_type = input("Type (positive/negative): ")

        if p_type.lower() == "positive":
            positive_set.add(perspectives)
            print("Added to positive perspectives")

        elif p_type.lower() == "negative":
            negative_set.add(perspectives)
            print("Added to negative perspectives")

        else:
            print("Invalid type")

    elif choice == "2":
        print("\nPositive Perspectives:")
        for i in positive_set:
            print("-", i)

    elif choice == "3":
        print("\nNegative Perspectives:")
        for i in negative_set:
            print("-", i)

    elif choice == "4":
        all_perspective = positive_set.union(negative_set)
        print("\nAll Perspectives:")
        for i in all_perspective:
            print("-", i)

    elif choice == "5":
        remove = input("Enter perspective to remove: ")

        if remove in positive_set:
            positive_set.remove(remove)
            print("Removed from positive list")

        elif remove in negative_set:
            negative_set.remove(remove)
            print("Removed from negative list")

        else:
            print("Perspective not found")

    elif choice == "6":
        print("Program Ended")
        break

    else:
        print("Invalid choice")