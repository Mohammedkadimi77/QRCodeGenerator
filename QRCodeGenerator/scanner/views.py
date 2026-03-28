from django.shortcuts import render
from django.http import JsonResponse
from core.models import QRCodeAction
import cv2
import numpy as np
from PIL import Image
import io

# Create your views here.

def scan(request):
    return render(request, 'scanner/scan.html')

def scan_api(request):
    if request.method == 'POST' and request.FILES.get('qr_image'):
        qr_image = request.FILES['qr_image']
        try:
            # Read image using PIL and ensure it's in RGB mode
            pil_img = Image.open(qr_image).convert('RGB')
            # Convert PIL image to OpenCV BGR format
            bg_img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
            # Convert to grayscale for better detection
            gray = cv2.cvtColor(bg_img, cv2.COLOR_BGR2GRAY)
            
            # Use OpenCV QRCodeDetector
            detector = cv2.QRCodeDetector()
            
            # Try detectAndDecode (often more robust for a single QR)
            data, points, straight_qrcode = detector.detectAndDecode(gray)
            results = []
            
            if data:
                results.append({'data': data, 'type': 'QRCODE'})
                # Save to history
                QRCodeAction.objects.create(
                    action_type='SCANNED',
                    content=data
                )
            else:
                # Try detectAndDecodeMulti if detectAndDecode fails
                retval, decode_info, points, straight_qrcode = detector.detectAndDecodeMulti(gray)
                if retval:
                    for info in decode_info:
                        if info:
                            results.append({'data': info, 'type': 'QRCODE'})
                            # Save to history
                            QRCodeAction.objects.create(
                                action_type='SCANNED',
                                content=info
                            )
            
            if results:
                return JsonResponse({'success': True, 'results': results})
            
            return JsonResponse({'success': False, 'message': 'No QR code found in the image. Try a clearer or closer shot.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': f'Error processing image: {str(e)}'})
            
    return JsonResponse({'success': False, 'message': 'Invalid request or missing image.'}, status=400)
