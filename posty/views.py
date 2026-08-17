from django.shortcuts import render
from rest_framework import viewsets
from django.http import HttpResponse
from .serializers import PostSerializer, CommentSerializer
from .models import Post, Coment
# Create your views here.

def home(request):
    return HttpResponse('Привет')

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer



class CommentViewSet(viewsets.ModelViewSet):
    queryset = Coment.objects.all()
    serializer_class = CommentSerializer