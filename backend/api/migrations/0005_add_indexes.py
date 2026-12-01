from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0004_event_is_live'),
    ]

    operations = [
        migrations.AddIndex(
            model_name='event',
            index=models.Index(fields=['date', 'time'], name='event_date_time_idx'),
        ),
        migrations.AddIndex(
            model_name='attendancerecord',
            index=models.Index(fields=['event', 'date'], name='attendance_event_date_idx'),
        ),
        migrations.AddIndex(
            model_name='attendancerecord',
            index=models.Index(fields=['student', 'date'], name='attendance_student_date_idx'),
        ),
        migrations.AddIndex(
            model_name='enrollment',
            index=models.Index(fields=['event', 'student'], name='enrollment_event_student_idx'),
        ),
    ]
