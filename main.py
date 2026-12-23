import diagnostics
import database
import seed_data

def setup_if_needed():
    database.init_db()
    if not diagnostics.get_categories():
        seed_data.seed_data()

def main():
    setup_if_needed()
    print("=== Welcome to FixFlow IT Support ===")

    while True:
        categories = diagnostics.get_categories()
        print("\nSelect an Issue Category:")
        for idx, cat in enumerate(categories, 1):
            print(f"{idx}. {cat}")
        print(f"{len(categories) + 1}. Exit")

        choice = input("\nEnter choice number: ").strip()
        if not choice.isdigit():
            print("Please enter a valid number.")
            continue

        choice_num = int(choice)
        if choice_num == len(categories) + 1:
            print("Exiting FixFlow. Have a great day!")
            break
        elif 1 <= choice_num <= len(categories):
            selected_category = categories[choice_num - 1]
            handle_category(selected_category)
        else:
            print("Invalid choice. Try again.")

def handle_category(category):
    issues = diagnostics.get_issues_by_category(category)
    print(f"\n--- {category} Issues ---")
    for idx, issue in enumerate(issues, 1):
        print(f"{idx}. {issue[1]}")
    print(f"{len(issues) + 1}. Back")

    choice = input("\nSelect an issue: ").strip()
    if not choice.isdigit():
        print("Invalid input.")
        return

    choice_num = int(choice)
    if choice_num == len(issues) + 1 or not (1 <= choice_num <= len(issues)):
        return

    issue_id, issue_title, question = issues[choice_num - 1]
    print(f"\nIssue: {issue_title}")
    print(f"Quick Check: {question}")

    solutions = diagnostics.get_solutions_for_issue(issue_id)
    for sol_id, step, worked, failed in solutions:
        print(f"\nSuggested Fix: {step}")
        print(f"(Worked: {worked} times | Failed: {failed} times)")
        ans = input("Did this fix the issue? (y/n): ").strip().lower()
        if ans == 'y':
            diagnostics.record_feedback(sol_id, True)
            diagnostics.log_ticket(issue_title, 'Resolved', f'Fixed using: {step}')
            print("Awesome! Ticket logged as Resolved.")
            return
        else:
            diagnostics.record_feedback(sol_id, False)

    notes = input("\nNo suggested fix worked. Enter extra notes to escalate: ").strip()
    diagnostics.log_ticket(issue_title, 'Escalated', notes)
    print("Ticket logged as Escalated for further review.")

if __name__ == '__main__':
    main()