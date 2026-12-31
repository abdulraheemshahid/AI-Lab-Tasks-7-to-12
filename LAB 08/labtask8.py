import re
from collections import deque

campus = {
    "Helpdesk": ["Main Hall", "Courtyard"],
    "Main Hall": ["Helpdesk", "Library", "Registrar"],
    "Courtyard": ["Helpdesk", "Clinic", "Sports Office"],
    "Library": ["Main Hall"],
    "Registrar": ["Main Hall", "Clinic"],
    "Clinic": ["Courtyard", "Registrar"],
    "Sports Office": ["Courtyard"]
}

services = {
    "Library": ({"library", "books", "book", "borrow", "return"},
                "Take the book to the library counter."),
    "Registrar": ({"register", "registration", "enrol", "enroll", "courses"},
                  "Ask the registrar about adding a course."),
    "Clinic": ({"clinic", "nurse", "doctor", "medical"},
               "Ask at the clinic reception."),
    "Sports Office": ({"sports", "football", "cricket", "team"},
                      "Ask about team practice at the sports office.")
}


def directions(goal):
    line = deque(["Helpdesk"])
    came_from = {"Helpdesk": None}
    visited = []
    while line:
        place = line.popleft()
        visited.append(place)
        if place == goal:
            break
        for next_place in campus[place]:
            if next_place not in came_from:
                came_from[next_place] = place
                line.append(next_place)

    if goal not in came_from:
        return [], visited
    path = []
    while goal is not None:
        path.append(goal)
        goal = came_from[goal]
    return path[::-1], visited


def guide(request):
    tokens = set(re.findall(r"[a-z]+", request.lower()))
    hits = {}
    for office, (keywords, reply) in services.items():
        score = len(tokens & keywords)
        if score:
            hits[office] = score

    if not hits:
        print("Try library, registration, clinic or sports.")
        return
    strongest = max(hits.values())
    choices = [office for office in hits if hits[office] == strongest]
    if len(choices) > 1:
        print("Which service do you mean?", " or ".join(choices))
        return

    office = choices[0]
    path, visited = directions(office)
    if not path:
        print("Please ask the helpdesk for directions.")
        return
    print("Service:", office)
    print("BFS:", ", ".join(visited))
    print("Route:", " -> ".join(path))
    print(services[office][1])


if __name__ == "__main__":
    print("Student Campus Guide (practice map)")
    guide(input("Request: "))
