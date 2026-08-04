from apps.category.models import Tag, Category


def custom_global_context(request):

    categories = Category.objects.all()
    tags = Tag.objects.all()

    return {
        'categories': categories,
        'tags': tags,
    }
