from django.contrib import admin
from .models import (
    PersonalInfo, Education, WorkExperience, 
    Skill, SkillCategory, Project, SoftSkill
)


class EducationInline(admin.StackedInline):
    model = Education
    extra = 1
    fields = ('institution', 'degree', 'start_date', 'end_date', 'is_current', 'description', 'order')
    verbose_name = "Освіта"
    verbose_name_plural = "Освіта"


class WorkExperienceInline(admin.StackedInline):
    model = WorkExperience
    extra = 1
    fields = ('company', 'position', 'start_date', 'end_date', 'is_current', 'description', 'order')
    verbose_name = "Досвід роботи"
    verbose_name_plural = "Досвід роботи"


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ('name', 'category', 'level', 'order')
    verbose_name = "Навичка"
    verbose_name_plural = "Навички"


class ProjectInline(admin.StackedInline):
    model = Project
    extra = 1
    fields = ('title', 'description', 'technologies', 'url', 'github_url', 'start_date', 'end_date', 'order')
    verbose_name = "Проєкт"
    verbose_name_plural = "Проєкти"


class SoftSkillInline(admin.TabularInline):
    model = SoftSkill
    extra = 1
    fields = ('name', 'description', 'order')
    verbose_name = "М'яка навичка"
    verbose_name_plural = "М'які навички"


@admin.register(PersonalInfo)
class PersonalInfoAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'slug', 'role', 'email', 'is_active', 'updated_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'role', 'slug']
    inlines = [EducationInline, WorkExperienceInline, SkillInline, ProjectInline, SoftSkillInline]
    fieldsets = (
        ('Основна інформація', {
            'fields': ('first_name', 'last_name', 'slug', 'tagline', 'role', 'summary', 'photo', 'is_active')
        }),
        ('Контакти', {
            'fields': ('email', 'phone', 'location', 'english_level')
        }),
        ('Соціальні мережі', {
            'fields': ('linkedin', 'github', 'website'),
            'classes': ('collapse',)
        }),
        ('Метадані', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    readonly_fields = ['created_at', 'updated_at']
    prepopulated_fields = {'slug': ('first_name', 'last_name')}


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']
    ordering = ['order', 'name']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['institution', 'degree', 'personal_info', 'start_date', 'end_date', 'is_current']
    list_filter = ['is_current', 'start_date']
    search_fields = ['institution', 'degree', 'personal_info__first_name', 'personal_info__last_name']
    date_hierarchy = 'start_date'


@admin.register(WorkExperience)
class WorkExperienceAdmin(admin.ModelAdmin):
    list_display = ['company', 'position', 'personal_info', 'start_date', 'end_date', 'is_current']
    list_filter = ['is_current', 'start_date']
    search_fields = ['company', 'position', 'personal_info__first_name', 'personal_info__last_name']
    date_hierarchy = 'start_date'


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'personal_info', 'level', 'order']
    list_filter = ['category', 'level']
    search_fields = ['name', 'personal_info__first_name', 'personal_info__last_name']
    list_editable = ['level', 'order']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'personal_info', 'start_date', 'end_date', 'url']
    list_filter = ['start_date']
    search_fields = ['title', 'description', 'personal_info__first_name', 'personal_info__last_name']
    date_hierarchy = 'start_date'


@admin.register(SoftSkill)
class SoftSkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'personal_info', 'order']
    search_fields = ['name', 'personal_info__first_name', 'personal_info__last_name']
    list_editable = ['order']

