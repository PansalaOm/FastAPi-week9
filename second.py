
# This exercise covers object referencing and OOP encapsulation.
from __future__ import annotations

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
        self.assigned_agent: Agent | None = None

    def summary(self) -> str:
        return (
            f"Subject: {self.subject}, "
            f"Priority: {self.priority}, "
            f"Status: {self.status}, "
            f"Created: {self.created_date}"
        )


class Agent:

    def __init__(self, name: str, agent_id: int) -> None:
        self.name = name
        self.agent_id = agent_id
        self.assigned_tickets: list[Ticket] = []

    def assign_ticket(self, ticket: Ticket) -> None:
        self.assigned_tickets.append(ticket)
        ticket.assigned_agent = self

    def display_agent(self) -> None:
        print(f"Agent Name: {self.name}")
        print(f"Agent ID: {self.agent_id}")
        print("Assigned Tickets:")

        for ticket in self.assigned_tickets:
            print(ticket.summary())


if __name__ == "__main__":
    ticket1 = Ticket(
        "Login problem",
        "High",
        "Open",
        datetime(2026, 12, 21)
    )

    # print(ticket1.summary())

    agent1 = Agent("Om", 1)

    agent1.assign_ticket(ticket1)

    agent1.display_agent()
