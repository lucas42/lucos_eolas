from django.db import migrations


def set_build_up_intensity(apps, schema_editor):
    FestivalPeriod = apps.get_model('metadata', 'FestivalPeriod')
    FestivalPeriod.objects.filter(
        name='Christmas build-up', festival__name='Christmas'
    ).update(intensity=0.5)


class Migration(migrations.Migration):

    dependencies = [
        ('metadata', '0058_festivalperiod_intensity'),
    ]

    operations = [
        migrations.RunPython(set_build_up_intensity, migrations.RunPython.noop),
    ]
