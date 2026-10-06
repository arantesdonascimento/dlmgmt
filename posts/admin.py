from django.contrib import admin
# App Model
from .models import Post, Task, Category   #, Company

from invoicemanager.models import Customer


class PostAdmin(admin.ModelAdmin):
    """Customizing Admin Interface"""
    list_editable = ['draft']
    list_display_links = ['task']
    list_filter = ['updated', 'created']
    search_fields = ['task', 'content']
    prepopulated_fields = {'slug': ('task',)}
    #list_display = ['id', 'task', 'category', 'published', 'updated', 'draft', 'image']
    #list_display = ['id', 'task', 'company', 'category', 'published', 'updated', 'draft']
    list_display = ['id', 'task', 'customer', 'category', 'published', 'updated', 'draft']


# Register the custom Admins
admin.site.register(Task)
#admin.site.register(Company)
#admin.site.register(Customer)
admin.site.register(Category)
admin.site.register(Post, PostAdmin)



