from abc import ABC,abstractmethod
class notification(ABC):
    @abstractmethod
    def send(self):
        pass
class EmailNotification(notification):
    def send(self,message):
        print(message,"Sent via Email")
class SMSNotification(notification):
    def send(self,message):
        print(message,"Sent via SMS")
class WhatsAppNotification(notification):
    def send(self,message):
        print(message,"Sent via WhatsApp")
class PushNotification(notification):
    def send(self,message):
        print(message,"Sent via PushNotification")
notifications=[EmailNotification(),SMSNotification(),WhatsAppNotification(),PushNotification()]
for notification in notifications:
    notification.send("Hi there")