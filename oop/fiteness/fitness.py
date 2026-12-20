import json
from datetime import datetime, timedelta

class Exercise:
    def __init__(self, name, sets, reps):
        self.name = name 
        self.sets = int(sets)
        self.reps = int(reps)

    def total_reps(self):
        return self.sets * self.reps
    
    def summary(self):
        print(f" - {self.name}: {self.sets} sets x {self.reps} reps ({self.total_reps()} total)")


    def to_dict(self):
        return {"name": self.name, "sets": self.sets, "reps": self.reps}
    

class Workout:
    def __init__(self, date, notes=""):
        self.date = date
        self.exercises = []
        self.notes = notes

    
    def add_exercise(self, exercise):
        self.exercises.append(exercise)

    def total_reps(self):
        return sum(ex.total_reps() for ex in self.exercises)
    

    def show_summary(self):
        print(f"\nDate: {self.date}")
        for ex in self.exercises:
           ex.summary()
           print(f"Total Reps: {self.total_reps()}")
        if self.notes: print(f"Notes: {self.notes}")


    def to_dict(self):
       return {
            "date": self.date,
            "notes": self.notes,
            "exercises": [ex.to_dict() for ex in self.exercises],
        }
    

class WorkoutLog:
    def __init__(self, owner):
        self.owner = owner
        self.workouts = []
        self.file_name = f"{self.owner.lower()}_log.json"


    def log_workout(self, workout):
        self.workouts.append(workout)
        self.save_to_json()


    def total_reps_ever(self):
        grand_total = sum(w.total_reps() for w in self.workouts)
        print(f"\n>>> Lifetime Reps for {self.owner}: {grand_total}") 


    def save_to_json(self):
        data = [w.to_dict() for w in self.workouts]
        with open(self.file_name, 'w') as f:
            json.dump(data, f, indent=4)


    def load_from_json(self):
        try:
            with open(self.file_name, 'r') as f:
                data = json.load(f)
                for w_data in data:
                     w = Workout(w_data['date'], w_data['notes'])
                for e_data in w_data['exercises']:
                    w.add_exercise(Exercise(e_data['name'], e_data['sets'], e_data['reps']))
                    self.workouts.append(w)
        except FileNotFoundError:
            pass