from django.db import migrations, models
from django.utils.text import slugify


def make_category_slugs_unique(apps, schema_editor):
    Category = apps.get_model("category", "Category")
    alias = schema_editor.connection.alias
    used = set()
    for category in Category.objects.using(alias).order_by("pk"):
        base = (category.slug or slugify(category.title) or f"kategoriya-{category.pk}")[:100]
        candidate = base
        suffix = 2
        while candidate in used:
            tail = f"-{suffix}"
            candidate = f"{base[:100 - len(tail)]}{tail}"
            suffix += 1
        if category.slug != candidate:
            category.slug = candidate
            category.save(update_fields=["slug"])
        used.add(candidate)


class Migration(migrations.Migration):
    dependencies = [
        ("category", "0002_alter_category_title_alter_tag_title"),
    ]

    operations = [
        migrations.RunPython(make_category_slugs_unique, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="category",
            name="slug",
            field=models.SlugField(db_index=True, max_length=100, unique=True),
        ),
    ]
