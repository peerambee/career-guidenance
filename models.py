from django.db import models

class Career(models.Model):
    name = models.CharField(max_length=100)
    interest = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class CareerSkill(models.Model):   # 👈 THIS IS IMPORTANT
    career = models.ForeignKey(Career, on_delete=models.CASCADE)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)


class Roadmap(models.Model):
    career = models.ForeignKey(Career, on_delete=models.CASCADE)
    step = models.CharField(max_length=200)