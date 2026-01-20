from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Route, Airport
from .forms import RouteForm, SearchQ1Form, SearchQ2Form, SearchQ3Form
from .utils import find_nth_node, find_longest_duration_node, find_shortest_path

def home(request):
    return render(request, 'home.html')

def add_route(request):
    if request.method == 'POST':
        form = RouteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Route added successfully!')
            return redirect('add_route')
    else:
        form = RouteForm()
    
    # Show existing routes for context
    routes = Route.objects.all().order_by('-id')[:10]
    return render(request, 'add_route.html', {'form': form, 'routes': routes})

def q1_view(request):
    result = None
    path = []
    error = None
    
    if request.method == 'POST':
        form = SearchQ1Form(request.POST)
        if form.is_valid():
            start_airport = form.cleaned_data['start_airport']
            n = form.cleaned_data['n']
            position = form.cleaned_data['position']
            
            result_code, path_codes = find_nth_node(start_airport.code, n, position)
            
            if result_code:
                result = Airport.objects.get(code=result_code)
                path = path_codes
            else:
                error = "Path not found or incomplete."
    else:
        form = SearchQ1Form()
        
    return render(request, 'q1.html', {'form': form, 'result': result, 'path': path, 'error': error})

def q2_view(request):
    result_node = None
    max_duration = None
    path = []
    
    if request.method == 'POST':
        form = SearchQ2Form(request.POST)
        if form.is_valid():
            start_airport = form.cleaned_data['start_airport']
            furthest_code, duration, path_codes = find_longest_duration_node(start_airport.code)
            
            if furthest_code:
                result_node = Airport.objects.get(code=furthest_code)
                max_duration = duration
                path = path_codes
    else:
        form = SearchQ2Form()
        
    return render(request, 'q2.html', {'form': form, 'result_node': result_node, 'max_duration': max_duration, 'path': path})

def q3_view(request):
    cost = None
    path = []
    error = None
    
    if request.method == 'POST':
        form = SearchQ3Form(request.POST)
        if form.is_valid():
            start = form.cleaned_data['start_airport']
            end = form.cleaned_data['end_airport']
            
            c, p = find_shortest_path(start.code, end.code)
            
            if p:
                cost = c
                path = p
            else:
                error = "No path found."
    else:
        form = SearchQ3Form()
        
    return render(request, 'q3.html', {'form': form, 'cost': cost, 'path': path, 'error': error})
