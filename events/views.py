from django.db.models import Q, F, Count
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Event, Category
from .serializers import EventSerializer, CategorySerializer

class EventViewSet(viewsets.ModelViewSet):
   serializer_class = EventSerializer
   permission_classes = [IsAuthenticatedOrReadOnly]
   def get_queryset(self):
       queryset = Event.objects.select_related(
           'category', 'organizer'
       ).prefetch_related('attendees').annotate(
           attendee_count=Count('attendees')
       )
       if self.action == 'list':
           queryset = queryset.filter(is_active=True)
       return queryset
   @action(detail=False, methods=['get'])
   def budget_or_webdev(self, request):
       events = self.get_queryset().filter(
           Q(price__lt=50) | Q(category__slug='web-dev')
       )
       serializer = self.get_serializer(events, many=True)
       return Response(serializer.data)
   @action(detail=False, methods=['get'])
   def over_capacity(self, request):
       events = self.get_queryset().filter(
           attendee_count__gt=F('max_capacity')
       )
       serializer = self.get_serializer(events, many=True)
       return Response(serializer.data)

class CategoryViewSet(viewsets.ModelViewSet):
   queryset = Category.objects.all()
   serializer_class = CategorySerializer
   permission_classes = [IsAuthenticatedOrReadOnly]
