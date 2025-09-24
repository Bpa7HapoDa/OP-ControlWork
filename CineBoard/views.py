from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from .models import Movie, Genre, Tag
from .forms import MovieForm, CommentForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import FormView
from django.contrib.auth import login
from django.shortcuts import redirect

class MovieListView(ListView):
    model = Movie
    template_name = 'cineboard/movie_list.html'
    context_object_name = 'movies'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q')
        genre = self.request.GET.get('genre')
        tag = self.request.GET.get('tag')
        sort = self.request.GET.get('sort')
        if q:
            qs = qs.filter(title__icontains=q)
        if genre:
            qs = qs.filter(genre__name__iexact=genre)
        if tag:
            qs = qs.filter(tags__name__iexact=tag)
        if sort == 'rating':
            qs = qs.order_by('-rating')
        return qs.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['genres'] = Genre.objects.all()
        return context

class MovieDetailView(DetailView):
    model = Movie
    template_name = 'cineboard/movie_detail.html'
    context_object_name = 'movie'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['comment_form'] = CommentForm()
        return context

class MovieCreateView(LoginRequiredMixin, CreateView):
    model = Movie
    form_class = MovieForm
    template_name = 'cineboard/movie_form.html'
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class MovieUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Movie
    form_class = MovieForm
    template_name = 'cineboard/movie_form.html'
    def test_func(self):
        obj = self.get_object()
        return self.request.user == obj.created_by or self.request.user.is_staff

class MovieDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Movie
    template_name = 'cineboard/movie_confirm_delete.html'
    success_url = reverse_lazy('cineboard:movie_list')
    def test_func(self):
        obj = self.get_object()
        return self.request.user == obj.created_by or self.request.user.is_staff

from django.views import View
class AddCommentView(LoginRequiredMixin, View):
    def post(self, request, pk):
        movie = get_object_or_404(Movie, pk=pk)
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.movie = movie
            comment.author = request.user
            comment.save()
        return redirect('cineboard:movie_detail', pk=pk)


