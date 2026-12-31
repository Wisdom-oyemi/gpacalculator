# Holds different schemes and the logic for calculating GPA

SCHEMES = {
    "howard_undergrad": {
        "name": "Howard (Undergraduate)",
        "points": {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0},
    },
    "howard_grad": {
        "name": "Howard (Graduate)",
        "points": {"A+": 4.0, "A": 4.0, "A-": 3.7, "B+": 3.3, "B": 3.0, "B-": 2.7,
                   "C+": 2.3, "C": 2.0, "C-": 1.7, "D": 1.0, "F": 0.0},
    },
    #TO DO: Check actual scheme
    #"rutgers_undergrad": {
    #    "name": "Rutgers (Undergraduate)",
    #    "points": {"A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0},
    #


}


class Student:
    def __init__(self, courses: list, points: dict):
        self._courses = courses  # [{"name": str, "credits": number, "grade": str}]
        self._points = points

    def calc_gpa(self) -> float:
        total_credits = 0
        total_points = 0
        for course in self._courses:
            credits = float(course["credits"])
            grade = str(course["grade"]).strip().upper()
            if not 0 < credits <= 30:
                raise ValueError("Credits must be between 0 and 30.")
            if grade not in self._points:
                raise ValueError(f"'{grade}' is not a grade in this scheme.")
            total_credits += credits
            total_points += credits * self._points[grade]
        if total_credits == 0:
            raise ValueError("Add at least one course.")
        return total_points / total_credits