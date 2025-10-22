from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
import json


class APIResponseMiddleware(MiddlewareMixin):
    """
    Middleware لتحسين استجابات API
    """
    
    def process_response(self, request, response):
        # فقط للطلبات API
        if request.path.startswith('/api/'):
            # إضافة headers للـ CORS
            response['Access-Control-Allow-Origin'] = '*'
            response['Access-Control-Allow-Methods'] = 'GET, POST, PUT, DELETE, OPTIONS'
            response['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'
            
            # تحسين استجابة الأخطاء
            if response.status_code >= 400:
                try:
                    content = json.loads(response.content)
                    if 'detail' in content:
                        content['message'] = content.pop('detail')
                    response.content = json.dumps(content, ensure_ascii=False)
                except:
                    pass
        
        return response


class RequestLoggingMiddleware(MiddlewareMixin):
    """
    Middleware لتسجيل الطلبات
    """
    
    def process_request(self, request):
        if request.path.startswith('/api/'):
            print(f"API Request: {request.method} {request.path}")
            if request.method in ['POST', 'PUT', 'PATCH']:
                try:
                    body = request.body.decode('utf-8')
                    if body:
                        print(f"Request Body: {body[:200]}...")
                except:
                    pass
