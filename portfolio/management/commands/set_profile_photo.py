"""Rai foto iha database: python manage.py set_profile_photo [dalan/ba/foto.jpg]"""
import mimetypes

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from portfolio.models import Profile


class Command(BaseCommand):
    help = "Rai foto perfil iha database (default: media/perfil/profile.jpg). Dadus seluk la muda."

    def add_arguments(self, parser):
        parser.add_argument("path", nargs="?", default=str(settings.BASE_DIR / "media" / "perfil" / "profile.jpg"))

    def handle(self, *args, **options):
        profile = Profile.objects.defer("photo_data").first()
        if not profile:
            raise CommandError("Seidauk iha perfil. Kria perfil iha /painel/ ka run seed_data uluk.")
        mime = mimetypes.guess_type(options["path"])[0]
        if mime not in {"image/jpeg", "image/png", "image/webp"}:
            raise CommandError("Uza ficheiru JPG, PNG ka WEBP.")
        try:
            data = open(options["path"], "rb").read()
        except OSError as exc:
            raise CommandError(f"Ficheiru la hetan: {exc}")
        if len(data) > settings.MAX_UPLOAD_MB * 1024 * 1024:
            raise CommandError(f"Foto boot liu (máximu {settings.MAX_UPLOAD_MB} MB).")
        Profile.objects.filter(pk=profile.pk).update(photo_data=data, photo_mime=mime)
        self.stdout.write(self.style.SUCCESS(f"Foto rai ona iha database ba perfil: {profile.full_name}"))
