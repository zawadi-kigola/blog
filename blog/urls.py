from django.urls import path
from .views import BlogListView, BlogDetailedListView

urlpatterns = [
    path('', BlogListView.as_view(), name='home'),
    path("post/<int:pk>/",BlogDetailedListView.as_view(),name="post_detail"),
]
