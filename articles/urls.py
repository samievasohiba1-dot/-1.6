from django.urls import path
from .views import ArticleListView, ArticleDetailView, CommentListCreateView, CommentDetailView

urlpatterns = [
    path('', ArticleListView.as_view(), name='article_list'),
    path('<int:pk>/', ArticleDetailView.as_view(), name='article_detail'),
    path('<int:article_id>/comments/', CommentListCreateView.as_view(), name='comment_list_create'),
    path('comments/<int:pk>/', CommentDetailView.as_view(), name='comment_detail'),
]
