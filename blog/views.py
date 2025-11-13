from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import rest_framework as filters

from .models import BlogPost
from .serializers import BlogPostSerializer


# -------------------------------
# ✅ BlogPost FilterSet
# -------------------------------
class BlogPostFilter(filters.FilterSet):
    author = filters.CharFilter(
        field_name='author',
        lookup_expr='icontains'
    )
    created_after = filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='gte'
    )
    created_before = filters.DateTimeFilter(
        field_name='created_at',
        lookup_expr='lte'
    )
    tags = filters.CharFilter(
        field_name='tags',
        lookup_expr='icontains'
    )

    class Meta:
        model = BlogPost
        fields = ['author', 'created_after', 'created_before', 'tags']


# -------------------------------
# ✅ BlogPost ViewSet
# -------------------------------
class BlogPostViewSet(viewsets.ModelViewSet):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

    # Enable filtering, searching, sorting
    filter_backends = [
        SearchFilter,
        OrderingFilter,
        DjangoFilterBackend
    ]

    # Search by title and content
    search_fields = ['title', 'content']

    # Sort by created_at or title
    ordering_fields = ['created_at', 'title']

    # Enable FilterSet
    filterset_class = BlogPostFilter
