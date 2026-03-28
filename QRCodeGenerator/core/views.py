from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
from .models import QRCodeAction
import qrcode
import io
import base64
import os
from datetime import datetime

# Create your views here.

def home(request):
    return render(request, 'core/home.html')

def history(request):
    actions = QRCodeAction.objects.all().order_by('-created_at')
    return render(request, 'core/history.html', {'actions': actions})

def generate_qr(request):
    if request.method == 'POST':
        data = request.POST.get('content', '')
        fill_color = request.POST.get('fill_color', 'black')
        back_color = request.POST.get('back_color', 'white')
        box_size = int(request.POST.get('box_size', 10))
        border = int(request.POST.get('border', 4))
        
        if not data:
            return JsonResponse({'error': 'No content provided'}, status=400)
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=box_size,
            border=border,
        )
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        
        # Save to buffer for preview
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        img_str = base64.b64encode(buffer.getvalue()).decode()
        
        # Save to media
        if not os.path.exists(settings.MEDIA_ROOT):
            os.makedirs(settings.MEDIA_ROOT)
        
        filename = f"qr_{datetime.now().strftime('%Y%m%d%H%M%S')}.png"
        filepath = os.path.join(settings.MEDIA_ROOT, filename)
        img.save(filepath)
        
        # Save to history
        QRCodeAction.objects.create(
            action_type='GENERATED',
            content=data,
            image_url=f"{settings.MEDIA_URL}{filename}"
        )
        
        return JsonResponse({
            'image_data': img_str,
            'download_url': f"{settings.MEDIA_URL}{filename}"
        })
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)
