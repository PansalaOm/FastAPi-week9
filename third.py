from second import Ticket
from datetime import datetime

# Create 20 tickets
tickets = [
    Ticket(1, "Login issue", "High", "Open", "2026-12-01"),
    Ticket(2, "Payment failed", "High", "Closed", "2026-12-02"),
    Ticket(3, "UI problem", "Low", "Open", "2026-12-03"),
    Ticket(4, "Server error", "High", "Open", "2026-12-04"),
    Ticket(5, "Password reset", "Medium", "Closed", "2026-12-05"),
    Ticket(6, "Database issue", "High", "Open", "2026-12-06"),
    Ticket(7, "Page loading", "Low", "Open", "2026-12-07"),
    Ticket(8, "Email issue", "Medium", "Closed", "2026-12-08"),
    Ticket(9, "API error", "High", "Open", "2026-12-09"),
    Ticket(10, "Profile update", "Low", "Closed", "2026-12-10"),
    Ticket(11, "Registration issue", "Medium", "Open", "2026-12-11"),
    Ticket(12, "App crash", "High", "Open", "2026-12-12"),
    Ticket(13, "Notification issue", "Low", "Closed", "2026-12-13"),
    Ticket(14, "Upload failed", "Medium", "Open", "2026-12-14"),
    Ticket(15, "Network issue", "High", "Closed", "2026-12-15"),
    Ticket(16, "Dashboard issue", "Low", "Open", "2026-12-16"),
    Ticket(17, "Search issue", "Medium", "Open", "2026-12-17"),
    Ticket(18, "Security issue", "High", "Open", "2026-12-18"),
    Ticket(19, "Logout issue", "Low", "Closed", "2026-12-19"),
    Ticket(20, "Report issue", "Medium", "Open", "2026-12-20")
]


open_tickets = [ticket for ticket in tickets if ticket.status == "Open"]
closed_tickets = [ticket for ticket in tickets if ticket.status == "Closed"]

print("Total open tickets:", len(open_tickets))
print("Total closed tickets:", len(closed_tickets))


# 2. Group tickets by priority

grouped_tickets = {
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
    key=lambda ticket: datetime.strptime(ticket.created_date, "%Y-%m-%d")
)

print("\nTickets sorted by created date:")

for ticket in sorted_tickets:
    print(ticket.id, ticket.title, ticket.created_date)


# 4. Display open tickets
print("\nOpen tickets:")

for ticket in open_tickets:
    print(ticket.title)


# 5. Display closed tickets
print("\nClosed tickets:")

for ticket in closed_tickets:
    print(ticket.title)
