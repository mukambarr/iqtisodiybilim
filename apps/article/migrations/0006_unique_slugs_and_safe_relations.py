import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
from django.utils.text import slugify


def make_slugs_unique(apps, schema_editor):
    alias = schema_editor.connection.alias
    for model_name, fallback in (("Article", "maqola"), ("Event", "tadbir")):
        Model = apps.get_model("article", model_name)
        used = set()
        for item in Model.objects.using(alias).order_by("pk"):
            base = (item.slug or slugify(item.title) or f"{fallback}-{item.pk}")[:200]
            candidate = base
            suffix = 2
            while candidate in used:
                tail = f"-{suffix}"
                candidate = f"{base[:200 - len(tail)]}{tail}"
                suffix += 1
            if item.slug != candidate:
                item.slug = candidate
                item.save(update_fields=["slug"])
            used.add(candidate)


class Migration(migrations.Migration):
    dependencies = [
        ("article", "0005_event_date"),
        ("category", "0003_unique_category_slug"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(make_slugs_unique, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="article",
            name="slug",
            field=models.SlugField(db_index=True, max_length=200, unique=True),
        ),
        migrations.AlterField(
            model_name="event",
            name="slug",
            field=models.SlugField(db_index=True, max_length=200, unique=True),
        ),
        migrations.AlterField(
            model_name="article",
            name="author",
            field=models.ForeignKey(
                blank=True,
                limit_choices_to={"is_staff": True},
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="article_author",
                to=settings.AUTH_USER_MODEL,
            ),
        ),
        migrations.AlterField(
            model_name="article",
            name="category",
            field=models.ForeignKey(
                db_index=True,
                on_delete=django.db.models.deletion.PROTECT,
                related_name="article_category",
                to="category.category",
            ),
        ),
    ]
