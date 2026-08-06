from apps.category.models.categories import Category

def custom_global_context(request):
    return {'categories': Category.objects.all()}