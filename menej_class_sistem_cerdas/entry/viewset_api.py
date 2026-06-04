from .models import Content
from .serializers import ContentSerializers
from rest_framework import viewsets, permissions
from rest_framework.authentication import TokenAuthentication

class ContentViewSet(viewsets.ModelViewSet):
    queryset = Content.objects.all()
    serializers_class = ContentSerializers
    authentication_classes = [TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]