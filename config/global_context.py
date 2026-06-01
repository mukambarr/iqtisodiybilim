from apps.category.models import Tag, Category


def global_context(request):

    categories = Category.objects.all()
    tags = Tag.objects.all()

    data = {
        'categories': categories,
        'tags': tags,
    }

    return data
