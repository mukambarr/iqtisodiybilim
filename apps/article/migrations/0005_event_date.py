from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("article", "0004_alter_article_author"),
    ]

    operations = [
        migrations.AddField(
            model_name="event",
            name="event_date",
            field=models.DateTimeField(blank=True, null=True),
        ),
    ]
