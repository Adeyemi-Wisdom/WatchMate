
from django.urls import path, include
from watchlist_app.views import movie_list, movie_details, my_own

urlpatterns = [
    path('list/', movie_list, name='movie-list'),
    # path('<int:pk>', movie_details, name='movie-detail'),
    path('<int:id>', my_own, name='movie-sample'),
    
]
