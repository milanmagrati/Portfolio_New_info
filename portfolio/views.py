import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from .forms import ContactForm
from .models import Profile, Project, Skill, TimelineItem


@require_GET
def landing_page(request):
    profile = Profile.objects.first()
    skills = list(Skill.objects.all())
    projects = list(Project.objects.filter(featured=True))
    timeline_items = list(TimelineItem.objects.all())

    projects_json = json.dumps(
        [
            {
                'slug': p.slug,
                'title': p.title,
                'category': p.get_category_display(),
                'categoryKey': p.category,
                'tagline': p.tagline,
                'summary': p.summary,
                'problem': p.problem_statement,
                'highlights': p.highlights_list(),
                'metric': p.impact_metric,
                'tech': p.tech_list(),
                'github': p.github_url,
                'live': p.live_url,
            }
            for p in projects
        ]
    )

    context = {
        'profile': profile,
        'skills': skills,
        'projects': projects,
        'timeline_items': timeline_items,
        'projects_json': projects_json,
        'skill_categories': Skill.CATEGORY_CHOICES,
        'project_categories': Project.CATEGORY_CHOICES,
    }
    return render(request, 'portfolio/landing.html', context)


@require_POST
def contact_submit(request):
    if request.content_type == 'application/json':
        try:
            payload = json.loads(request.body.decode('utf-8'))
        except (ValueError, UnicodeDecodeError):
            return JsonResponse(
                {'ok': False, 'error': 'Invalid request payload.'},
                status=400,
            )
    else:
        payload = request.POST

    form = ContactForm(payload)
    if form.is_valid():
        msg = form.save()
        return JsonResponse(
            {
                'ok': True,
                'message': (
                    f'Thanks {msg.name}! Your message has been received and stored. '
                    'Milan will get back to you soon.'
                ),
            },
            status=201,
        )

    errors = {field: errs[0] for field, errs in form.errors.items()}
    return JsonResponse({'ok': False, 'errors': errors}, status=400)
