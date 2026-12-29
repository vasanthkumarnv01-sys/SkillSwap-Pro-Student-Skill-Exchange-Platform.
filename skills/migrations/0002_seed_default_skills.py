from django.db import migrations

DEFAULT_SKILLS = [
    "Python", "JavaScript", "React", "Django", "HTML & CSS",
    "SQL", "Graphic Design", "UI/UX Design", "Photography",
    "Video Editing", "Public Speaking", "Excel", "Data Analysis",
]

def add_default_skills(apps, schema_editor):
    Skill = apps.get_model("skills", "Skill")
    for name in DEFAULT_SKILLS:
        Skill.objects.get_or_create(name=name)

class Migration(migrations.Migration):
    dependencies = [("skills", "0001_initial")]
    operations = [migrations.RunPython(add_default_skills, migrations.RunPython.noop)]
