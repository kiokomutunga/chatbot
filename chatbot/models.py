from django.db import models

# Create your models here.
class Conversation(models.Model):
    session_id = models.CharField(max_length=100)
    role = models.CharField(max_length=100 , choices=[ ("user","User"),("Assistant","Assistant"),("system","system")])
    content = models.TextField(max_length=400)  
    timestamp = models.DateTimeField(auto_now=True)   


    def __str__(self):
        return f"{self.session_id} - {self.role}: {self.content[:30]}"                
                            


