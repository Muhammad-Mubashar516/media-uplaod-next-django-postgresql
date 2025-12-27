from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import MediaItem, Comment
from .serializers import MediaItemSerializer, CommentSerializer

class MediaItemViewSet(viewsets.ModelViewSet):
    queryset = MediaItem.objects.all().order_by('-created_at')
    serializer_class = MediaItemSerializer

    # 👇 ACTION 1: LIKE
    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        item = self.get_object()
        item.likes += 1
        item.save()
        return Response({'status': 'liked', 'likes': item.likes})

    # 👇 ACTION 2: DISLIKE
    @action(detail=True, methods=['post'])
    def dislike(self, request, pk=None):
        item = self.get_object()
        item.dislikes += 1
        item.save()
        return Response({'status': 'disliked', 'dislikes': item.dislikes})

    # 👇 ACTION 3: ADD COMMENT
    @action(detail=True, methods=['post'])
    def add_comment(self, request, pk=None):
        item = self.get_object()
        # Frontend se data lo (author, text)
        serializer = CommentSerializer(data=request.data)
        
        if serializer.is_valid():
            # Save karo aur link karo is item se
            serializer.save(media_item=item)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)