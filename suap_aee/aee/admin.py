from django.contrib import admin
from .models import Estudante, Necessidade, Acompanhamento, PEI, HistoricoPEI

admin.site.register(Estudante)
admin.site.register(Necessidade)
admin.site.register(Acompanhamento)
admin.site.register(PEI)
admin.site.register(HistoricoPEI)