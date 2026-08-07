from apps.category.models.categories import Category
from apps.category.models.tags import Tag

def custom_global_context(request):
    return {
        'categories': Category.objects.all(),
        "tags": Tag.objects.all(),
    }
