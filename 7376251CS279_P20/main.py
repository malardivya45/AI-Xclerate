EVENTS_FILE = "events.txt"
REG_FILE = "registrations.txt"
from datetime import datetime
def read_events():
    events = []
    try:
        file = open(EVENTS_FILE, "r")
        for line in file:
            data = line.strip().split("|")
            if len(data) == 7:
                events.append(data)
        file.close()
    except FileNotFoundError:
        pass
    return events
def read_registrations():
    registrations = []
    try:
        file = open(REG_FILE, "r")
        for line in file:
            data = line.strip().split("|")
            if len(data) == 6:
                registrations.append(data)
        file.close()
    except FileNotFoundError:
        pass
    return registrations
def save_registrations(registrations):
    file = open(REG_FILE, "w")
    for record in registrations:
        file.write("|".join(record) + "\n")
    file.close()
def add_event():
    print("\n--- Add Event ---")
    event_id = input("Event ID: ").strip().upper()
    for event in read_events():
        if event[0] == event_id:
            print("Event ID already exists.")
            return
    name = input("Event Name: ").strip()
    date = input("Date (DD-MM-YYYY): ").strip()
    try:
        datetime.strptime(date, "%d-%m-%Y")
    except ValueError:
        print("Enter a valid date in DD-MM-YYYY format.")
        return
    slot = input("Time Slot (FN/AN): ").strip().upper()
    venue = input("Venue: ").strip()
    if event_id == "" or name == "" or date == "" or venue == "":
        print("Fields cannot be empty.")
        return
    if slot != "FN" and slot != "AN":
        print("Slot must be FN or AN.")
        return
    try:
        seats = int(input("Seat Limit: "))
        fee = int(input("Registration Fee: "))
        if seats <= 0 or fee < 0:
            print("Seats must be above 0 and fee cannot be negative.")
            return
    except ValueError:
        print("Enter numbers for seats and fee.")
        return
    line = event_id + "|" + name + "|" + date + "|" + slot + "|" + venue
    line = line + "|" + str(seats) + "|" + str(fee)
    file = open(EVENTS_FILE, "a")
    file.write(line + "\n")
    file.close()
    print("Event added successfully.")
def view_events():
    print("\n--- All Events ---")
    events = read_events()
    if len(events) == 0:
        print("No events found.")
        return
    for event in events:
        print("ID:", event[0])
        print("Name:", event[1])
        print("Date:", event[2])
        print("Slot:", event[3])
        print("Venue:", event[4])
        print("Seats:", event[5])
        print("Fee:", event[6])
        print("-------------------")
def register_participant():
    print("\n--- Register Participant ---")
    event_id = input("Event ID: ").strip().upper()
    events = read_events()
    selected_event = []
    for event in events:
        if event[0] == event_id:
            selected_event = event
            break
    if selected_event == []:
        print("Event not found.")
        return
    regno = input("Register Number: ").strip().upper()
    name = input("Participant Name: ").strip()
    dept = input("Department: ").strip()
    phone = input("Phone Number: ").strip()
    if regno == "" or name == "" or dept == "" or phone == "":
        print("Fields cannot be empty.")
        return
    if not phone.isdigit() or len(phone) != 10:
        print("Phone number must contain 10 digits.")
        return
    registrations = read_registrations()
    for record in registrations:
        if record[0] == event_id and record[1] == regno:
            print("Participant already registered for this event.")
            return
    for record in registrations:
        if record[1] == regno and record[5] == "REGISTERED":
            for event in events:
                if event[0] == record[0]:
                    if event[2] == selected_event[2] and event[3] == selected_event[3]:
                        print("Date and time slot conflict with another event.")
                        return
    registered_count = 0
    for record in registrations:
        if record[0] == event_id and record[5] == "REGISTERED":
            registered_count = registered_count + 1
    if registered_count < int(selected_event[5]):
        status = "REGISTERED"
        print(name, "registered successfully.")
    else:
        status = "WAITLIST"
        position = 1
        for record in registrations:
            if record[0] == event_id and record[5] == "WAITLIST":
                position = position + 1
        print(selected_event[1], "is full.")
        print(name, "added to waitlist at position", position)
    line = event_id + "|" + regno + "|" + name + "|" + dept + "|" + phone + "|" + status
    file = open(REG_FILE, "a")
    file.write(line + "\n")
    file.close()
def cancel_registration():
    print("\n--- Cancel Registration ---")
    event_id = input("Event ID: ").strip().upper()
    regno = input("Register Number: ").strip().upper()
    registrations = read_registrations()
    found = []
    for record in registrations:
        if record[0] == event_id and record[1] == regno:
            found = record
            break
    if found == []:
        print("Registration not found.")
        return
    registrations.remove(found)
    if found[5] == "WAITLIST":
        save_registrations(registrations)
        print("Removed from waitlist.")
        return
    print("Registration cancelled.")
    events = read_events()
    selected_event = []
    for event in events:
        if event[0] == event_id:
            selected_event = event
            break
    if selected_event != []:
        for record in registrations:
            if record[0] == event_id and record[5] == "WAITLIST":
                conflict = False
                for other_record in registrations:
                    if other_record[1] == record[1] and other_record[5] == "REGISTERED":
                        for event in events:
                            if event[0] == other_record[0]:
                                if event[2] == selected_event[2] and event[3] == selected_event[3]:
                                    conflict = True
                if not conflict:
                    record[5] = "REGISTERED"
                    print(record[2], "moved from waitlist to REGISTERED.")
                    break

    save_registrations(registrations)
def event_report():
    print("\n--- Event Report ---")
    event_id = input("Event ID: ").strip().upper()
    selected_event = []
    for event in read_events():
        if event[0] == event_id:
            selected_event = event
            break
    if selected_event == []:
        print("Event not found.")
        return
    registrations = read_registrations()
    registered = 0
    waiting = 0
    for record in registrations:
        if record[0] == event_id:
            if record[5] == "REGISTERED":
                registered = registered + 1
            elif record[5] == "WAITLIST":
                waiting = waiting + 1
    total_fee = registered * int(selected_event[6])
    print("Event Name:", selected_event[1])
    print("Seat Limit:", selected_event[5])
    print("Registered:", registered)
    print("Waitlist:", waiting)
    print("Registration Fee:", selected_event[6])
    print("Fees Collected:", total_fee)
def participant_events():
    print("\n--- Participant Events ---")
    regno = input("Register Number: ").strip().upper()
    registrations = read_registrations()
    events = read_events()
    found = False
    for record in registrations:
        if record[1] == regno and record[5] == "REGISTERED":
            for event in events:
                if event[0] == record[0]:
                    print(event[0], "|", event[1], "|", event[2], "|", event[3])
                    found = True
    if not found:
        print("No confirmed events found for this participant.")
def main():
    while True:
        print("\n===== EVENT REGISTRATION SYSTEM =====")
        print("1. Add Event")
        print("2. View Events")
        print("3. Register Participant")
        print("4. Cancel Registration")
        print("5. Event Report")
        print("6. Participant Events")
        print("7. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            add_event()
        elif choice == "2":
            view_events()
        elif choice == "3":
            register_participant()
        elif choice == "4":
            cancel_registration()
        elif choice == "5":
            event_report()
        elif choice == "6":
            participant_events()
        elif choice == "7":
            print("Thank you!")
            break
        else:
            print("Invalid choice. Enter 1 to 7.")
main()
