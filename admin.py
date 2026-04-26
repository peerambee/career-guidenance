from django.contrib import admin
from .models import Career, Skill, CareerSkill, Roadmap

admin.site.register(Career)
admin.site.register(Skill)
admin.site.register(CareerSkill)
admin.site.register(Roadmap)