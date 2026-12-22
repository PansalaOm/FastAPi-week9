from abc import ABC, abstractmethod

# Abstract Parent Class
class Notification(ABC):

    @abstractmethod
    def send(self) -> None:
        pass

# Child Class 1
class EmailNotification(Notification):

    def send(self) -> None:
        print("Email notification sent successfully!")

# Child Class 2
class SmsNotification(Notification):

    def send(self) -> None:
        print("SMS notification sent successfully!")

# email = EmailNotification()
# email.send()

# Sms = SmsNotification()
# Sms.send()

notifications: list[Notification] = [
    EmailNotification(),
    SmsNotification()
]

for notification in notifications:
    notification.send()