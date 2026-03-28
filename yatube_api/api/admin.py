from django.contrib import admin  # noqa: F401
from posts.models import Post, Group, Comment, Follow


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'author', 'pub_date', 'group')
    list_filter = ('author', 'pub_date', 'group')
    search_fields = ('text', 'author__username')
    list_display_links = ('id', 'text')


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'slug', 'description')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'slug')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'post', 'text', 'created')
    list_filter = ('author', 'post', 'created')
    search_fields = ('text', 'author__username', 'post__text')
    list_display_links = ('id', 'text')


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'following')
    list_filter = ('user', 'following')
    search_fields = ('user__username', 'following__username')