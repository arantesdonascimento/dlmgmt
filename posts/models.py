from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.urls import reverse

from comments.models import Comment
from .utils import get_read_time
from django.conf import settings

from django.utils import timezone
import datetime
from datetime import timedelta

from markdown_deux import markdown
from django.utils.text import slugify
from django.contrib.auth.models import User
from django.db.models.signals import pre_save
from django.utils.safestring import mark_safe

from invoicemanager.models import Customer



# from user_info.models import Profile


'''
class Company(models.Model):
    company_name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = 'Companies'

    def __str__(self):
        return self.company_name
'''

# feladatok megnevezese
class Task(models.Model):
    task_name = models.CharField(max_length=100, unique=False)

    class Meta:
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return self.task_name


class Category(models.Model):
    category_name = models.CharField(max_length=100)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.category_name


class Post(models.Model):
    STATUS = (
        ('fuggoben', 'fuggoben'),
        ('aktiv', 'aktiv'),
        ('kesobbi', 'kesobbi'),
        ('lezarva', 'lezarva'),
        )

    user = models.ForeignKey('user_info.Profile', on_delete=models.CASCADE, related_name='post')
    #title = models.CharField(max_length=120)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='post')
    #client = models.CharField(max_length=120, default='ceg neve')
    #company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='post')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='post')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='post')
    content = models.TextField(max_length=1000, blank=False)
    slug = models.SlugField(unique=True, null=True, blank=True)
    #draft = models.BooleanField(default=True)   #waiting for admission
    draft = models.BooleanField(default=False)
    read_time = models.IntegerField(default=0)
    updated = models.DateTimeField(auto_now=True, auto_now_add=False)
    created = models.DateTimeField(auto_now=False, auto_now_add=True)
    published = models.DateField(auto_now=False, auto_now_add=False, default=timezone.now)
    #image = models.ImageField(null=True, blank=True, upload_to='image')
    end_time = models.DateField(auto_now=False, auto_now_add=False, default=timezone.now)

    completed = models.BooleanField(default=False)
    completed_date = models.DateTimeField(blank=True, null=True)
    #due = models.DateField(auto_now=False, auto_now_add=False, blank=True, null=True)

    status = models.CharField(max_length=200, null=True, choices=STATUS)

    class Meta:
        #ordering = ['-created', '-updated']
        ordering = ['-created']

    def __str__(self):
        return self.task

    def get_absolute_url(self):
        return reverse("details", kwargs={"id": self.id})

    @property
    def comments(self):
        instance = self
        qs = Comment.objects.filter_by_instance(instance)
        return qs

    @property
    def get_content_type(self):
        instance = self
        content_type = ContentType.objects.get_for_model(instance.__class__)
        return content_type

# Counting the total views
    def get_markdown(self):
        content = self.content
        markdown_text = markdown(content)
        return mark_safe(markdown_text)

# downcounter
    @property
    def total_duration(self):
        """
        Entry's property for the total duration alloted
        """
        return self.end_time - self.published

    @property
    def time_left(self):
        """
        Entry's property for the total duration left
        """
        time = self.end_time - timezone.now().replace(microsecond=0)
        if time < timedelta(seconds=1):
            time = timedelta(seconds=0)
        return time

    @property
    def format_time_left(self):
        """
        Format the time left into Day-Hr-Min-Sec
        """
        time = self.end_time + timedelta(hours=5, minutes=30)
        return time.strftime("%m/%d/%Y %H:%M:%S")

    @property
    def is_active(self):
        """
        Check the Expiry of the Entry
        """
        return timezone.now() < self.end_time

    def time_left_sec(self):
        """
        Format the time left in seconds.
        """
        td = self.time_left
        seconds = td.seconds + td.days * 24 * 3600
        return seconds
# downcounter



# Signals Passing before saving to the DataBase
def pre_save_receiver(sender, instance, *args, **kwargs):
    if not instance.slug and instance.task:
        instance.slug = slugify(instance.task)
    if instance.content:
        html_string = instance.get_markdown()
        read_time_var = get_read_time(html_string)
        instance.read_time = read_time_var


pre_save.connect(pre_save_receiver, sender=Post)
