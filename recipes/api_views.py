from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Recipe, Like, Comment
from .serializers import RecipeSerializer, LikeSerializer, CommentSerializer

class RecipeViewSet(viewsets.ModelViewSet):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [permissions.IsAuthenticated(), permissions.IsAdminUser()]
        return [permissions.IsAuthenticatedOrReadOnly()]

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        recipe = self.get_object()
        like, created = Like.objects.get_or_create(recipe=recipe, user=request.user)
        if not created:
            return Response({'message': 'Already liked'})
        return Response({'message': 'Liked successfully'})

    @action(detail=True, methods=['post'])
    def comment(self, request, pk=None):
        recipe = self.get_object()
        comment = Comment.objects.create(recipe=recipe, user=request.user, text=request.data.get('text'))
        return Response(CommentSerializer(comment).data)
