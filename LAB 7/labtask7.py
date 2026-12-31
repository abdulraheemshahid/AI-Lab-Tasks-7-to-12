import re
from collections import deque

walkways = {
    "Helpdesk": ["Library", "Registration"],
    "Library": ["Helpdesk", "IT Desk"],
    "Registration": ["Helpdesk", "Accounts", "Exams"],
    "IT Desk": ["Library", "Exams"],
    "Accounts": ["Registration"],
    "Exams": ["Registration", "IT Desk"]
}

topics = {
    "Library": {"library", "borrow", "book", "books"},
    "Registration": {"register", "registration", "enroll", "enrolment"},
    "IT Desk": {"wifi", "password", "login", "portal"},
    "Accounts": {"fee", "fees", "challan", "payment"},
    "Exams": {"exam", "exams", "result", "results"}
}

advice = {
    "Library": "Ask the librarian about borrowing a book.",
    "Registration": "Ask the registrar about your course selection.",
    "IT Desk": "Ask for login help. Keep your password private.",
    "Accounts": "Take your fee challan to the accounts counter.",
    "Exams": "Check your exam details with the exams office."
}


def find_route(counter):
    waiting = deque([["Helpdesk"]])
    seen = {"Helpdesk"}
    checked = []
    while waiting:
        trail = waiting.popleft()
        here = trail[-1]
        checked.append(here)
        if here == counter:
            return trail, checked
        for stop in walkways[here]:
            if stop not in seen:
                seen.add(stop)
                waiting.append(trail + [stop])
    return [], checked


def help_student(question):
    words = re.findall(r"[a-z]+", question.lower().replace("wi-fi", "wifi"))
    matches = [desk for desk in topics if topics[desk].intersection(words)]
    if not matches:
        print("I could not match that. Please ask the helpdesk staff.")
        return
    if len(matches) > 1:
        print("Please ask about one service at a time.")
        return

    desk = matches[0]
    route, checked = find_route(desk)
    if not route:
        print("No route found. Please ask at the helpdesk.")
        return
    print("Service:", desk)
    print("Checked:", ", ".join(checked))
    print("Route:", " -> ".join(route))
    print(advice[desk])


if __name__ == "__main__":
    print("Campus helpdesk (practice map)")
    help_student(input("Question: "))
