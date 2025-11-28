from django.db import models
from django.utils.text import slugify


class PersonalInfo(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвище")
    slug = models.SlugField(max_length=200, unique=True, blank=True, null=True, verbose_name="URL (slug)", help_text="Унікальний URL для CV (наприклад: andrii-builuk). Залиште порожнім для автогенерації.")
    tagline = models.CharField(max_length=200, blank=True, verbose_name="Теглайн")
    role = models.CharField(max_length=200, verbose_name="Посада")
    summary = models.TextField(verbose_name="Короткий опис")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    location = models.CharField(max_length=200, verbose_name="Місцезнаходження")
    english_level = models.CharField(max_length=50, blank=True, verbose_name="Рівень англійської")
    photo = models.ImageField(upload_to='photos/', blank=True, null=True, verbose_name="Фото")
    linkedin = models.URLField(blank=True, verbose_name="LinkedIn")
    github = models.URLField(blank=True, verbose_name="GitHub")
    website = models.URLField(blank=True, verbose_name="Веб-сайт")
    is_active = models.BooleanField(default=True, verbose_name="Активний профіль")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Особиста інформація"
        verbose_name_plural = "Особиста інформація"
        ordering = ['-updated_at']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(f"{self.first_name} {self.last_name}")
            slug = base_slug
            counter = 1
            while PersonalInfo.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        if self.slug:
            from django.urls import reverse
            return reverse('cv_detail', kwargs={'slug': self.slug})
        return '/'


class Education(models.Model):
    personal_info = models.ForeignKey(PersonalInfo, on_delete=models.CASCADE, related_name='educations', verbose_name="Особа")
    institution = models.CharField(max_length=200, verbose_name="Навчальний заклад")
    degree = models.CharField(max_length=200, verbose_name="Ступінь/Спеціальність")
    start_date = models.DateField(verbose_name="Дата початку")
    end_date = models.DateField(null=True, blank=True, verbose_name="Дата закінчення")
    description = models.TextField(blank=True, verbose_name="Опис")
    is_current = models.BooleanField(default=False, verbose_name="Поточна освіта")
    order = models.IntegerField(default=0, verbose_name="Порядок відображення")

    class Meta:
        verbose_name = "Освіта"
        verbose_name_plural = "Освіта"
        ordering = ['-end_date', '-start_date']

    def __str__(self):
        return f"{self.institution} - {self.degree}"


class WorkExperience(models.Model):
    personal_info = models.ForeignKey(PersonalInfo, on_delete=models.CASCADE, related_name='work_experiences', verbose_name="Особа")
    company = models.CharField(max_length=200, verbose_name="Компанія")
    position = models.CharField(max_length=200, verbose_name="Посада")
    start_date = models.DateField(verbose_name="Дата початку")
    end_date = models.DateField(null=True, blank=True, verbose_name="Дата закінчення")
    description = models.TextField(verbose_name="Опис обов'язків")
    is_current = models.BooleanField(default=False, verbose_name="Поточна робота")
    order = models.IntegerField(default=0, verbose_name="Порядок відображення")

    class Meta:
        verbose_name = "Досвід роботи"
        verbose_name_plural = "Досвід роботи"
        ordering = ['-end_date', '-start_date']

    def __str__(self):
        return f"{self.company} - {self.position}"


class SkillCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва категорії")
    order = models.IntegerField(default=0, verbose_name="Порядок відображення")

    class Meta:
        verbose_name = "Категорія навичок"
        verbose_name_plural = "Категорії навичок"
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class Skill(models.Model):
    personal_info = models.ForeignKey(PersonalInfo, on_delete=models.CASCADE, related_name='skills', verbose_name="Особа")
    name = models.CharField(max_length=100, verbose_name="Назва навички")
    category = models.ForeignKey(SkillCategory, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Категорія")
    level = models.IntegerField(default=5, choices=[(i, i) for i in range(1, 11)], verbose_name="Рівень (1-10)")
    order = models.IntegerField(default=0, verbose_name="Порядок відображення")

    class Meta:
        verbose_name = "Навичка"
        verbose_name_plural = "Навички"
        ordering = ['category__order', 'order', 'name']

    def __str__(self):
        return f"{self.name} ({self.level}/10)"


class Project(models.Model):
    personal_info = models.ForeignKey(PersonalInfo, on_delete=models.CASCADE, related_name='projects', verbose_name="Особа")
    title = models.CharField(max_length=200, verbose_name="Назва проєкту")
    description = models.TextField(verbose_name="Опис")
    technologies = models.CharField(max_length=300, blank=True, verbose_name="Технології")
    url = models.URLField(blank=True, verbose_name="Посилання")
    github_url = models.URLField(blank=True, verbose_name="GitHub посилання")
    start_date = models.DateField(null=True, blank=True, verbose_name="Дата початку")
    end_date = models.DateField(null=True, blank=True, verbose_name="Дата закінчення")
    order = models.IntegerField(default=0, verbose_name="Порядок відображення")

    class Meta:
        verbose_name = "Проєкт"
        verbose_name_plural = "Проєкти"
        ordering = ['-end_date', '-start_date']

    def __str__(self):
        return self.title


class SoftSkill(models.Model):
    personal_info = models.ForeignKey(PersonalInfo, on_delete=models.CASCADE, related_name='soft_skills', verbose_name="Особа")
    name = models.CharField(max_length=200, verbose_name="Назва")
    description = models.TextField(blank=True, verbose_name="Опис")
    order = models.IntegerField(default=0, verbose_name="Порядок відображення")

    class Meta:
        verbose_name = "М'яка навичка"
        verbose_name_plural = "М'які навички"
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

