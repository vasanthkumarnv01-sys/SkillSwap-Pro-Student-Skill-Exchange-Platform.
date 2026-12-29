import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ("skills", "0001_initial"),
    ]
    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("bio", models.TextField(blank=True)),
                ("profile_pic", models.ImageField(default="default.png", upload_to="profiles/")),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
                ("skills_teach", models.ManyToManyField(blank=True, related_name="teach", to="skills.skill")),
                ("skills_learn", models.ManyToManyField(blank=True, related_name="learn", to="skills.skill")),
            ],
        ),
    ]
