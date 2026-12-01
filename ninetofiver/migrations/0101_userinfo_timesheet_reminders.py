from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('ninetofiver', '0100_leavetype_visibility_message_auto_approve'),
    ]

    operations = [
        migrations.AddField(
            model_name='userinfo',
            name='timesheet_reminders',
            field=models.BooleanField(default=True),
        ),
    ]
