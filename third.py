from datetime import datetime


class Ticket:

    def __init__(
        self,
        subject: str,
        priority: str,
        status: str,
        created_date: datetime
    ) -> None:
        self.subject = subject
        self.priority = priority
        self.status = status
        self.created_date = created_date


# Create 20 ticket objects
tickets: list[Ticket] = [
    Ticket("Login issue", "High", "Open", datetime(2026, 12, 1)),
    Ticket("Payment issue", "Low", "Closed", datetime(2026, 12, 2)),
    Ticket("Network issue", "Medium", "Open", datetime(2026, 12, 3)),
    Ticket("Server issue", "High", "Open", datetime(2026, 12, 4)),
    Ticket("Email issue", "Low", "Closed", datetime(2026, 12, 5)),
    Ticket("Password issue", "Medium", "Open", datetime(2026, 12, 6)),
    Ticket("Database issue", "High", "Closed", datetime(2026, 12, 7)),
    Ticket("Website issue", "Low", "Open", datetime(2026, 12, 8)),
    Ticket("API issue", "Medium", "Open", datetime(2026, 12, 9)),
    Ticket("App issue", "High", "Open", datetime(2026, 12, 10)),
    Ticket("UI issue", "Low", "Closed", datetime(2026, 12, 11)),
    Ticket("Security issue", "High", "Open", datetime(2026, 12, 12)),
    Ticket("Bug issue", "Medium", "Closed", datetime(2026, 12, 13)),
    Ticket("Upload issue", "Low", "Open", datetime(2026, 12, 14)),
    Ticket("Download issue", "Medium", "Open", datetime(2026, 12, 15)),
    Ticket("Cache issue", "High", "Closed", datetime(2026, 12, 16)),
    Ticket("Mobile issue", "Low", "Open", datetime(2026, 12, 17)),
    Ticket("Cloud issue", "Medium", "Closed", datetime(2026, 12, 18)),
    Ticket("Storage issue", "High", "Open", datetime(2026, 12, 19)),
    Ticket("Printer issue", "Low", "Closed", datetime(2026, 12, 20)),
]


open_ticket = [ticket for ticket in tickets if ticket.status == "Open"]

close_ticket = [ticket for ticket in tickets if ticket.status !="Open"]

print("open ticket is :", len(open_ticket))
print("open ticket is :", len(close_ticket))

# TASK 2: Group tickets by priority
grouped_tickets: dict[str, list[Ticket]] = {}

# A normal loop is clearer here because we build and update dictionary groups.
for ticket in tickets:

    if ticket.priority not in grouped_tickets:
        grouped_tickets[ticket.priority] = []

    grouped_tickets[ticket.priority].append(ticket)


print("\nTickets Grouped By Priority:")

for priority, ticket_list in grouped_tickets.items():
    print(priority, ":", len(ticket_list), "tickets")


# TASK 3: Sort tickets by created date
sorted_tickets = sorted(
    tickets,
    key=lambda ticket: ticket.created_date
)

print("\nTickets Sorted By Created Date:")

for ticket in sorted_tickets:
    print(ticket.subject, "-", ticket.created_date.date())
