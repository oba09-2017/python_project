from fitness import WorkoutLog, Workout, Exercise, datetime
#given the above imports, we can assume that the WorkoutLog, Workout, and Exercise classes are defined in the fitness module, along with the datetime class for handling date and time operations.

def main_menu():
    print("\n--- FITNESS TRACKER ---")
    name = input("Enter your name: ")
    log = WorkoutLog(name)
    log.load_from_json()

    while True:
        print(f"\nLogged in as: {log.owner}")
        print("1. Log a New Workout")
        print("2. Show All Workouts")
        print("3. Show Lifetime Stats")
        print("4. Exit")

        choice =  input("Select an option")


        if choice == '1':
            date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
            if not date: 
                date = datetime.now().strftime("%Y-%m-%d")
            notes = input("Any notes: ").strip()
            new_workout = Workout(date, notes)

            while True:
                # 1. Added .strip() to catch accidental spaces!
                ex_name = input("Exercise name (or 'done' to finish): ").strip()
                
                # 2. This will now successfully break the loop
                if ex_name.lower() == 'done': 
                    break 
                
                # Validation loop for Sets
                while True:
                    sets = input("Sets: ").strip()
                    if sets.isdigit(): 
                        break
                    print("Please enter a whole number.")

                # Validation loop for Reps
                while True:
                    reps = input("Reps: ").strip()
                    if reps.isdigit(): 
                        break
                    print("Please enter a whole number.")

                new_workout.add_exercise(Exercise(ex_name, sets, reps))
                print(f"--> Added {ex_name} to workout.")

            # 3. IMPORTANT: Moved these OUTSIDE the while loop!
            # It now only saves the workout AFTER you type 'done'
            log.log_workout(new_workout)
            print("Workout saved successfully!")

        elif choice == '2':
             if not log.workouts:
                 print("No workouts found.")
             else:
                 for w in log.workouts:
                     w.show_summary()

        elif choice == '3':
             log.total_reps_ever()

        elif choice == '4':
             print("Goodbye!")
             break
        else:
             print("Invalid choice, try again.")

if __name__ == "__main__":
    main_menu()