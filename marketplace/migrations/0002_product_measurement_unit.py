from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [('marketplace', '0001_initial')]
    operations = [migrations.AddField(
        model_name='product', name='measurement_unit',
        field=models.CharField(choices=[('kg','Kilogram (kg)'),('quintal','Quintal (100 kg)'),('tonne','Metric tonne (1000 kg)'),('gram','Gram (g)'),('litre','Litre (L)'),('dozen','Dozen'),('piece','Piece'),('bag','Bag'),('box','Box')], default='kg', max_length=20),
    )]
