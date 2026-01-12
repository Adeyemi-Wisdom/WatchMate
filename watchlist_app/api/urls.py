from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (WatchListLP, ReviewCreate, UserReview, StreamPlatformVS, ReviewList, ReviewDetails, MovieDetailAPIView)
# from watchmate.watchlist_app.api.views import (WatchListLP, ReviewCreate, UserReview, StreamPlatformVS, ReviewList, ReviewDetails, MovieDetailAPIView)
router = DefaultRouter()
router.register('stream', StreamPlatformVS, basename= 'streamplatform')

urlpatterns = [
    path('list/', WatchListLP.as_view(), name='movie-list'),
    path('<int:pk>/', MovieDetailAPIView.as_view(), name='movie-detail'),
    path('', include(router.urls)),
    path('<int:pk>/review-create', ReviewCreate.as_view(), name='review-create'),
    path('<int:pk>/review', ReviewList.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetails.as_view(), name='review-detail'),
    path('reviews/', UserReview.as_view(), name='user-review-detail'),
    path('list2/', WatchListLP.as_view(), name='watch-list'),
]