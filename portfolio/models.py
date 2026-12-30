from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=120, default='Milan Magrati')
    role_title = models.CharField(max_length=120, default='AI Engineer')
    education = models.CharField(
        max_length=200,
        default='Bachelor of Engineering in Information Technology',
    )
    tagline = models.TextField(
        default=(
            'Designing and shipping production-grade LLM systems, autonomous AI agents, '
            'and scalable machine learning pipelines.'
        )
    )
    bio = models.TextField()
    availability_status = models.CharField(
        max_length=160,
        default='Available for AI Engineering Roles & High-Impact Projects',
    )
    is_available = models.BooleanField(default=True)
    location = models.CharField(max_length=120, default='Open to Global Remote & Hybrid')
    email = models.EmailField(default='milan.magrati@ai-portfolio.dev')
    github_url = models.URLField(blank=True, default='https://github.com/milanmagrati')
    linkedin_url = models.URLField(blank=True, default='https://linkedin.com/in/milanmagrati')
    x_url = models.URLField(blank=True, default='https://x.com/milanmagrati')

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profile'

    def __str__(self) -> str:
        return f'{self.full_name} — {self.role_title}'


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('genai', 'LLMs & GenAI'),
        ('ai_ml', 'AI & Deep Learning'),
        ('backend', 'Python & Django'),
        ('mlops', 'MLOps & Data'),
    ]

    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    proficiency = models.PositiveSmallIntegerField(default=90)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self) -> str:
        return f'{self.name} ({self.get_category_display()})'


class Project(models.Model):
    CATEGORY_CHOICES = [
        ('genai', 'GenAI & Agents'),
        ('vision', 'Computer Vision'),
        ('mlops', 'MLOps & Systems'),
    ]

    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    tagline = models.CharField(max_length=200)
    summary = models.TextField()
    problem_statement = models.TextField()
    architecture_highlights = models.TextField(
        help_text='One architectural highlight per line.'
    )
    impact_metric = models.CharField(max_length=100)
    tech_stack = models.CharField(
        max_length=255,
        help_text='Comma-separated technologies (e.g. Python, PyTorch, Django).',
    )
    image_static_path = models.CharField(
        max_length=255,
        default='portfolio/images/project-rag.svg',
    )
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self) -> str:
        return self.title

    def tech_list(self) -> list[str]:
        return [item.strip() for item in self.tech_stack.split(',') if item.strip()]

    def highlights_list(self) -> list[str]:
        return [
            line.strip()
            for line in self.architecture_highlights.splitlines()
            if line.strip()
        ]


class TimelineItem(models.Model):
    ITEM_TYPE_CHOICES = [
        ('education', 'Education'),
        ('focus', 'AI Engineering Focus'),
        ('milestone', 'Engineering Milestone'),
    ]

    item_type = models.CharField(max_length=20, choices=ITEM_TYPE_CHOICES)
    title = models.CharField(max_length=160)
    organization = models.CharField(max_length=160)
    period = models.CharField(max_length=80)
    description = models.TextField()
    highlights = models.TextField(
        blank=True,
        help_text='Comma-separated coursework, badges, or key takeaways.',
    )
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self) -> str:
        return f'{self.title} ({self.organization})'

    def highlights_list(self) -> list[str]:
        return [item.strip() for item in self.highlights.split(',') if item.strip()]


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.name} — {self.subject}'
