grade_database = []

def determine_grade(marks_obtained):
    grading_scale = [
        (90, 'A+', 'Superb! Exemplary achievement in all areas.'),
        (80, 'A', 'Very good! Comprehensive understanding shown.'),
        (70, 'B', 'Well done! Competent performance overall.'),
        (60, 'C', 'Acceptable. Basic concepts grasped adequately.'),
        (50, 'D', 'Minimal pass. Considerable work needed.'),
        (0, 'F', 'Below standard. Remedial action recommended.')
    ]
    
    for threshold, letter, remark in grading_scale:
        if marks_obtained >= threshold:
            return {'letter_grade': letter, 'remarks': remark}
    
    return {'letter_grade': 'F', 'remarks': 'Below standard. Remedial action recommended.'}

def register_student_grade(student_name, score):
    if not isinstance(score, (int, float)):
        print("Error: Score must be a number")
        return None
    
    if score < 0 or score > 100:
        print("Error: Score must be in range 0-100")
        return None
    
    grade_info = determine_grade(score)
    
    student_entry = {
        'student': student_name,
        'score': score,
        'grade': grade_info['letter_grade'],
        'remarks': grade_info['remarks']
    }
    
    grade_database.append(student_entry)
    
    print("\n" + "─" * 55)
    print("EVALUATION RESULT")
    print("─" * 55)
    print(f"Name      : {student_name}")
    print(f"Score     : {score:.1f} / 100")
    print(f"Grade     : {grade_info['letter_grade']}")
    print(f"Remarks   : {grade_info['remarks']}")
    print("─" * 55 + "\n")
    
    return student_entry

def display_grade_database():
    if len(grade_database) == 0:
        print("\nDatabase is empty - No records to display\n")
        return
    
    print("\n" + "═" * 70)
    print(f"{'GRADE DATABASE - ALL ENTRIES':^70}")
    print("═" * 70)
    print(f"{'#':<4} {'Student Name':<20} {'Score':<10} {'Grade':<8} {'Remarks':<25}")
    print("─" * 70)
    
    for position, entry in enumerate(grade_database, start=1):
        print(f"{position:<4} {entry['student']:<20} {entry['score']:<10.1f} "
              f"{entry['grade']:<8} {entry['remarks']:<25}")
    
    print("═" * 70)
    print(f"Total Records: {len(grade_database)}")
    print("═" * 70 + "\n")

def get_statistics():
    if not grade_database:
        print("\nNo data available for statistics\n")
        return
    
    scores = [entry['score'] for entry in grade_database]
    average = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)
    
    print("\n" + "┌" + "─" * 48 + "┐")
    print(f"│ {'STATISTICAL SUMMARY':^46} │")
    print("├" + "─" * 48 + "┤")
    print(f"│ Average Score    : {average:>6.2f}                    │")
    print(f"│ Highest Score    : {highest:>6.1f}                    │")
    print(f"│ Lowest Score     : {lowest:>6.1f}                    │")
    print(f"│ Total Students   : {len(grade_database):>6}                    │")
    print("└" + "─" * 48 + "┘\n")

def run_calculator():
    print("╔" + "═" * 58 + "╗")
    print("║" + "STUDENT GRADE CALCULATOR - VERSION 2".center(58) + "║")
    print("╚" + "═" * 58 + "╝\n")
    
    while True:
        print("┌─── MENU OPTIONS ─────────────┐")
        print("│ 1 │ Enter Student Grade     │")
        print("│ 2 │ Display All Records     │")
        print("│ 3 │ View Statistics         │")
        print("│ 4 │ Exit Program            │")
        print("└──────────────────────────────┘")
        
        selection = input("\nSelect option (1-4): ").strip()
        
        if selection == '1':
            student_name = input("Enter student name: ").strip()
            if not student_name:
                print("Name cannot be empty!")
                continue
            
            try:
                marks = float(input("Enter marks obtained (0-100): "))
                register_student_grade(student_name, marks)
            except ValueError:
                print("Invalid input! Please enter a numeric value.")
        
        elif selection == '2':
            display_grade_database()
        
        elif selection == '3':
            get_statistics()
        
        elif selection == '4':
            print("\nExiting Grade Calculator. Goodbye!\n")
            break
        
        else:
            print("Invalid selection! Please choose 1-4.\n")

if __name__ == "__main__":
    run_calculator()
