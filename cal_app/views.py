# cal_app/views.py

from django.shortcuts import render
from django.http import JsonResponse
import json


# 1. Define the 'index' view (the missing piece)
def index(request):
    """Renders the initial calculator HTML template."""
    return render(request, 'cal_app/cal.html')


# 2. Keep the 'calculate_api' view for AJAX POST requests
def calculate_api(request):
    """Handles AJAX requests, performs calculation, and returns JSON."""
    if request.method == 'POST':
        try:
            # 1. Decode the JSON body
            data = json.loads(request.body)
            equation = data.get('equation', '').strip()

            result = None
            error_message = None

            if equation:
                # WARNING: Replace eval() with a safer parser!
                result = eval(equation)

            # Return a successful JSON response
            return JsonResponse({
                'success': True,
                'result': result,
                'equation': equation
            })

        except (SyntaxError, TypeError, NameError, ZeroDivisionError) as e:
            error_message = f"Error: {e}"
        except Exception as e:
            error_message = f"An unexpected error occurred: {e}"

        # Return an error JSON response
        return JsonResponse({
            'success': False,
            'error': error_message
        }, status=400)

    return JsonResponse({'error': 'Invalid request method.'}, status=405)