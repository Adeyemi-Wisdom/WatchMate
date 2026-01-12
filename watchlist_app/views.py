# from django.shortcuts import render
# from watchlist_app.models import Movie
# from django.http import JsonResponse
# # Create your views here.
# def movie_list(request):
#     movies = Movie.objects.all()
#     data = {
#         'movies': list(movies.values())
#     }   
#     return JsonResponse(data)
# def movie_details(request, pk):
#     movie = Movie.objects.get(pk=pk)
#     data = {
#         'name': movie.name,
#         'description': movie.description,
#         'active': movie.active
#     }
#     return JsonResponse(data)
# def my_own(request, id):
#     sample = Movie.objects.get(id=id)
#     data = {
#         'name': sample.name,
#         'active': sample.active
#     }
#     return JsonResponse(data)
   
    
        
    
