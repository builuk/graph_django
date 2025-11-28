from django.shortcuts import render, get_object_or_404
from django.http import FileResponse, Http404
from pathlib import Path
import json
from .models import PersonalInfo


def _build_graph_data(personal_info):
    skills = personal_info.skills.all()
    nodes = []
    edges = []
    
    role_short = personal_info.role.split('·')[0].strip() if '·' in personal_info.role else personal_info.role
    nodes.append({
        'id': 'me',
        'label': f"{personal_info.first_name}\n{personal_info.last_name}\n{role_short}",
        'type': 'center'
    })
    
    for skill in skills:
        skill_id = skill.name.lower().replace(' ', '-').replace('&', '').replace('&amp;', '').replace('/', '-')
        skill_id = ''.join(c for c in skill_id if c.isalnum() or c == '-')
        
        skill_type = 'tech'
        if skill.category:
            cat_name = skill.category.name.lower()
            if 'інструмент' in cat_name or 'tool' in cat_name:
                skill_type = 'tool'
        
        nodes.append({
            'id': skill_id,
            'label': skill.name,
            'type': skill_type
        })
        
        edges.append({
            'id': f'me-{skill_id}',
            'source': 'me',
            'target': skill_id
        })
    
    if personal_info.soft_skills.exists():
        nodes.append({
            'id': 'softskills',
            'label': 'Soft Skills',
            'type': 'soft'
        })
        edges.append({
            'id': 'me-softskills',
            'source': 'me',
            'target': 'softskills'
        })
    
    return nodes, edges


def cv_view(request):
    personal_info = PersonalInfo.objects.filter(is_active=True).first()
    
    if not personal_info:
        return render(request, 'cv/no_cv.html')
    
    nodes, edges = _build_graph_data(personal_info)
    
    context = {
        'personal_info': personal_info,
        'graph_nodes': json.dumps(nodes),
        'graph_edges': json.dumps(edges),
    }
    
    return render(request, 'cv/cv.html', context)


def cv_detail_view(request, slug):
    personal_info = get_object_or_404(PersonalInfo, slug=slug, is_active=True)
    
    nodes, edges = _build_graph_data(personal_info)
    
    context = {
        'personal_info': personal_info,
        'graph_nodes': json.dumps(nodes),
        'graph_edges': json.dumps(edges),
    }
    
    return render(request, 'cv/cv.html', context)


def builuk_view(request):
    personal_info = PersonalInfo.objects.filter(is_active=True).first()
    
    if not personal_info:
        return render(request, 'cv/no_cv.html')
    
    skills = personal_info.skills.all()
    nodes = []
    edges = []
    
    role_short = personal_info.role.split('·')[0].strip() if '·' in personal_info.role else personal_info.role
    nodes.append({
        'id': 'me',
        'label': f"{personal_info.first_name}\n{personal_info.last_name}\n{role_short}",
        'type': 'center'
    })
    
    for skill in skills:
        skill_id = skill.name.lower().replace(' ', '-').replace('&', '').replace('&amp;', '').replace('/', '-')
        skill_id = ''.join(c for c in skill_id if c.isalnum() or c == '-')
        
        skill_type = 'tech'
        if skill.category:
            cat_name = skill.category.name.lower()
            if 'інструмент' in cat_name or 'tool' in cat_name:
                skill_type = 'tool'
        
        nodes.append({
            'id': skill_id,
            'label': skill.name,
            'type': skill_type
        })
        
        edges.append({
            'id': f'me-{skill_id}',
            'source': 'me',
            'target': skill_id
        })
    
    if personal_info.soft_skills.exists():
        nodes.append({
            'id': 'softskills',
            'label': 'Soft Skills',
            'type': 'soft'
        })
        edges.append({
            'id': 'me-softskills',
            'source': 'me',
            'target': 'softskills'
        })
    
    context = {
        'personal_info': personal_info,
        'graph_nodes': json.dumps(nodes),
        'graph_edges': json.dumps(edges),
    }
    
    return render(request, 'cv/builuk.html', context)


def node_view(request, node_name):
    base_dir = Path(__file__).resolve().parent.parent
    node_file = base_dir / 'nodes' / f'{node_name}.html'
    
    if node_file.exists() and node_file.is_file():
        return FileResponse(open(node_file, 'rb'), content_type='text/html')
    else:
        raise Http404("Node not found")

