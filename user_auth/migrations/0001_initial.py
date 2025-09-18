from django.db import migrations, models

class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Member',
            fields=[
                ('user_id', models.CharField(max_length=64, primary_key=True)),
                ('password', models.CharField(max_length=64)),
                ('username', models.CharField(max_length=64, null=True, blank=True)),
            ],
        ),
    ]
