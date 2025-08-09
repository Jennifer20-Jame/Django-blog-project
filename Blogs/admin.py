from django.contrib import admin
from .models import Post

class PostAdmin(admin.ModelAdmin):
    list_display = ('id','title', 'author', 'content', 'date_created')

    def save_model(self, request, obj, form, change):
        """
        Automatically populate author fields for blogs created from django admin
        """
        obj.author = request.user
        super().save_model(request, obj, form, change)


admin.site.register(Post, PostAdmin)

