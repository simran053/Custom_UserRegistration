from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager


class CustomUserManager(BaseUserManager):
    def create_user(self,email,name,password=None):
        if not email:
            raise ValueError('Email is not Present')
        nemail=self.normalize_email(email)
        UO=self.model(email=email,name=name)
        UO.set_password(password)
        UO.save()
        return UO
    
    def create_superuser(self,email,name,password):
        UO=self.create_user(email,name,password)
        UO.is_staff=True
        UO.is_superuser=True
        UO.save()




class CustomUser(AbstractBaseUser,PermissionsMixin):
    email=models.EmailField(primary_key=True)
    name=models.CharField(max_length=100)
    is_active=models.BooleanField(default=True)
    is_staff=models.BooleanField(default=False)
    is_superuser=models.BooleanField(default=False)
    objects=CustomUserManager()
    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['name']