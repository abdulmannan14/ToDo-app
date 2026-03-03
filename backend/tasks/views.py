from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from .models import Task, Category, Tag
from .serializers import (
    TaskSerializer, 
    TaskListSerializer, 
    CategorySerializer, 
    TagSerializer
)


class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet for CRUD operations on tasks with filtering and search
    """
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'due_date', 'priority', 'order']
    ordering = ['-created_at']

    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user).select_related('category').prefetch_related('tags')
        
        # Filter by completion status
        completed = self.request.query_params.get('completed', None)
        if completed is not None:
            queryset = queryset.filter(completed=completed.lower() == 'true')
        
        # Filter by priority
        priority = self.request.query_params.get('priority', None)
        if priority:
            queryset = queryset.filter(priority=priority)
        
        # Filter by category
        category = self.request.query_params.get('category', None)
        if category:
            queryset = queryset.filter(category_id=category)
        
        # Filter by tag
        tag = self.request.query_params.get('tag', None)
        if tag:
            queryset = queryset.filter(tags__id=tag)
        
        # Filter by due date
        due_date = self.request.query_params.get('due_date', None)
        if due_date:
            queryset = queryset.filter(due_date__date=due_date)
        
        return queryset

    def get_serializer_class(self):
        if self.action == 'list':
            return TaskListSerializer
        return TaskSerializer

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Get task statistics"""
        tasks = self.get_queryset()
        return Response({
            'total': tasks.count(),
            'completed': tasks.filter(completed=True).count(),
            'pending': tasks.filter(completed=False).count(),
            'high_priority': tasks.filter(priority='high', completed=False).count(),
        })

    @action(detail=True, methods=['post'])
    def toggle_complete(self, request, pk=None):
        """Toggle task completion status"""
        task = self.get_object()
        task.completed = not task.completed
        task.save()
        serializer = self.get_serializer(task)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def reorder(self, request):
        """Reorder tasks for drag & drop"""
        task_orders = request.data.get('task_orders', [])
        for item in task_orders:
            try:
                task = Task.objects.get(id=item['id'], user=request.user)
                task.order = item['order']
                task.save(update_fields=['order'])
            except Task.DoesNotExist:
                pass
        return Response({'status': 'success'})


class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet for CRUD operations on categories
    """
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user)


class TagViewSet(viewsets.ModelViewSet):
    """
    ViewSet for CRUD operations on tags
    """
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tag.objects.filter(user=self.request.user)
