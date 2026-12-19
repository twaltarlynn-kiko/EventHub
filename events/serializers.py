from rest_framework import serializers
from .models import User, Category, Event

class UserSerializer(serializers.ModelSerializer):
   class Meta:
       model = User
       fields = ['id', 'email', 'first_name', 'last_name']

class CategorySerializer(serializers.ModelSerializer):
   class Meta:
       model = Category
       fields = '__all__'

class EventSerializer(serializers.ModelSerializer):
   category = serializers.PrimaryKeyRelatedField(
       queryset=Category.objects.all()
   )
   attendee_count = serializers.IntegerField(read_only=True)
   class Meta:
       model = Event
       fields = '__all__'

