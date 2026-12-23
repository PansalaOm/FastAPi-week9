
from second import Ticket
from datetime import datetime

# Create 20 tickets
tickets = [
    Ticket("Login issue", "High", "Open", datetime(2026, 12, 1)),
    Ticket("Payment failed", "High", "Closed", datetime(2026, 12, 2)),
    Ticket("UI problem", "Low", "Open", datetime(2026, 12, 3)),
    Ticket("Server error", "High", "Open", datetime(2026, 12, 4)),
    Ticket("Password reset", "Medium", "Closed", datetime(2026, 12, 5)),
    Ticket("Database issue", "High", "Open", datetime(2026, 12, 6)),
    Ticket("Page loading", "Low", "Open", datetime(2026, 12, 7)),
    Ticket("Email issue", "Medium", "Closed", datetime(2026, 12, 8)),
    Ticket("API issue", "High", "Open", datetime(2026, 12, 9)),
    Ticket("Profile update", "Low", "Closed", datetime(2026, 12, 10)),
    Ticket("Registration issue", "Medium", "Open", datetime(2026, 12, 11)),
    Ticket("App crash", "High", "Open", datetime(2026, 12, 12)),
    Ticket("Notification issue", "Low", "Closed", datetime(2026, 12, 13)),
    Ticket("Upload failed", "Medium", "Open", datetime(2026, 12, 14)),
    Ticket("Network issue", "High", "Closed", datetime(2026, 12, 15)),
    Ticket("Dashboard issue", "Low", "Open", datetime(2026, 12, 16)),
    Ticket("Search issue", "Medium", "Open", datetime(2026, 12, 17)),
    Ticket("Security issue", "High", "Open", datetime(2026, 12, 18)),
    Ticket("Logout issue", "Low", "Closed", datetime(2026, 12, 19)),
    Ticket("Report issue", "Medium", "Open", datetime(2026, 12, 20))
]

# 1. Count open and closed tickets

# List comprehension is clearer for filtering tickets.
open_tickets = [ticket for ticket in tickets if ticket.status == "Open"]
closed_tickets = [ticket for ticket in tickets if ticket.status == "Closed"]

print("Total open tickets:", len(open_tickets))
print("Total closed tickets:", len(closed_tickets))


# 2. Group tickets by priority

# Normal loop is clearer for grouping because
# we append tickets into different dictionary lists.

grouped_tickets: dict[str, list[Ticket]] = {
    "High": [],
    "Medium": [],
    "Low": []
}

for ticket in tickets:
    grouped_tickets[ticket.priority].append(ticket)

print("\nTickets grouped by priority:")

for priority, ticket_list in grouped_tickets.items():
    print(priority, ":", len(ticket_list), "tickets")


# 3. Sort tickets by created date

sorted_tickets = sorted(
    tickets,
    key=lambda ticket: ticket.created_date
)

print("\nTickets sorted by created date:")

for ticket in sorted_tickets:
    print(ticket.subject, ticket.created_date)


# 4. Display open tickets

print("\nOpen tickets:")

for ticket in open_tickets:
    print(ticket.subject)


# 5. Display closed tickets

print("\nClosed tickets:")

for ticket in closed_tickets:
    print(ticket.subject)
