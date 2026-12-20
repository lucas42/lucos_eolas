from django.db import migrations

NAME = 'Eurovision Song Contest'


def populate_eurovision(apps, schema_editor):
    Festival = apps.get_model('metadata', 'Festival')
    if Festival.objects.filter(name__iexact=NAME).exists():
        return
    Festival.objects.create(name=NAME, wikipedia_slug='Eurovision_Song_Contest')


class Migration(migrations.Migration):

    dependencies = [
        ('metadata', '0056_alter_creativeworktype_category_and_more'),
    ]

    operations = [
        migrations.RunPython(populate_eurovision, migrations.RunPython.noop),
    ]
