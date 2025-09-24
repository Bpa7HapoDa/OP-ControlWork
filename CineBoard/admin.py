from django.contrib import admin
from .models import Genre, Tag, Movie, Comment

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id','name')

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id','name')

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('id','title','genre','release_date','rating')
    list_filter = ('genre','tags')
    search_fields = ('title','description')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id','author','movie','created_at')
    search_fields = ('author__username','text')
