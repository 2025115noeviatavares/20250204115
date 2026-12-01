import mimetypes

from django.conf import settings
from django.db import migrations

ALLOWED = {"image/jpeg", "image/png", "image/webp"}


def copy_photo_to_db(apps, schema_editor):
    """Foto antigu (ficheiru iha media/) kopia ba database. Se ficheiru la iha, la halo buat ida."""
    Profile = apps.get_model("portfolio", "Profile")
    for profile in Profile.objects.filter(photo_mime="").exclude(photo="").exclude(photo__isnull=True):
        path = settings.MEDIA_ROOT / str(profile.photo.name)
        try:
            data = path.read_bytes()
        except OSError:
            continue
        mime = mimetypes.guess_type(str(path))[0]
        if mime not in ALLOWED or not data:
            continue
        # update() la muda updated_at no la toka kampu seluk
        Profile.objects.filter(pk=profile.pk).update(photo_data=data, photo_mime=mime)


class Migration(migrations.Migration):

    dependencies = [
        ("portfolio", "0003_profile_photo_database"),
    ]

    operations = [
        migrations.RunPython(copy_photo_to_db, migrations.RunPython.noop),
    ]
