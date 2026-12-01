from django.db import migrations, models


class Migration(migrations.Migration):
    """Aumenta koluna foun ba foto perfil iha database. La hamoos dadus ne'ebé iha ona."""

    dependencies = [
        ("portfolio", "0002_portfolio_lengkap"),
    ]

    operations = [
        migrations.AddField(
            model_name="profile",
            name="photo_data",
            field=models.BinaryField(blank=True, editable=False, null=True, verbose_name="Fotografia perfil (database)"),
        ),
        migrations.AddField(
            model_name="profile",
            name="photo_mime",
            field=models.CharField(blank=True, default="", editable=False, max_length=40, verbose_name="Tipu fotografia"),
        ),
        migrations.AlterField(
            model_name="profile",
            name="photo",
            field=models.ImageField(blank=True, null=True, upload_to="perfil/", verbose_name="Fotografia perfil (antigu, ficheiru)"),
        ),
    ]
