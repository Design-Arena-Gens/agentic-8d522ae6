import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from django.contrib.auth.models import User
from blog.models import Post
from django.utils import timezone
from django.utils.text import slugify

# Create superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: admin/admin123')

# Get or create a user for posts
user = User.objects.filter(username='admin').first()

# Create sample posts
posts_data = [
    {
        'title': 'Welcome to Django Blog',
        'content': '''Welcome to our Django Blog! This is a fully functional blog application built with Django, featuring posts, comments, and an admin interface.

Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It's perfect for building content-driven websites like this blog.

Feel free to explore the admin panel to create your own posts and manage comments!'''
    },
    {
        'title': 'Getting Started with Django',
        'content': '''Django is one of the most popular web frameworks for Python. It follows the Model-View-Template (MVT) architectural pattern and includes many built-in features.

Some key features of Django include:
- ORM (Object-Relational Mapping)
- Admin interface
- Authentication system
- Form handling
- Template engine
- URL routing

This makes it incredibly powerful for building web applications quickly and efficiently.'''
    },
    {
        'title': 'Building a Blog with Django',
        'content': '''Creating a blog with Django is straightforward and educational. In this project, we've implemented:

1. Post model with title, content, author, and publication date
2. Comment system with moderation
3. Admin interface for content management
4. Clean and responsive templates
5. Pagination for better user experience

The Django admin interface makes it easy to create and manage blog posts without writing any additional code. Just navigate to /admin/ and log in!'''
    }
]

for post_data in posts_data:
    slug = slugify(post_data['title'])
    if not Post.objects.filter(slug=slug).exists():
        post = Post.objects.create(
            title=post_data['title'],
            slug=slug,
            author=user,
            content=post_data['content'],
            status='published',
            published_date=timezone.now()
        )
        print(f'Created post: {post.title}')

print('Sample data created successfully!')
