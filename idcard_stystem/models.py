from django.db import models

# Model to store user information
class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='user_photos/')
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.name

# Model to store card templates
class Template(models.Model):
    template_name = models.CharField(max_length=100)
    template_image = models.ImageField(upload_to='templates/')
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.template_name

# Model to store orders
class Order(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Printed', 'Printed'),
        ('Shipped', 'Shipped'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    template = models.ForeignKey(Template, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"Order {self.id} - {self.status}"
