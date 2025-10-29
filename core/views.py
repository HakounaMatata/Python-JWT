from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from .models import Item
from .serializers import SerializeItem

class ItemListView(APIView):
    permission_classes = [IsAuthenticated] 
    def get(self, request, format=None):
        items = Item.objects.all() 
        serializer = SerializeItem(items, many=True)  
        return Response(serializer.data)
    
class TokenObtainPairView(APIView):
    def post(self, request):
        from rest_framework_simplejwt.tokens import RefreshToken
        from django.contrib.auth import authenticate

        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
            })
        else:
            return Response({"detail": "Invalid credentials"}, status=400)


class TokenRefreshView(APIView):
    def post(self, request):
        refresh_token = request.data.get('refresh')
        try:
            refresh = RefreshToken(refresh_token)
            access_token = refresh.access_token
            return Response({'access': str(access_token)})
        except Exception:
            return Response({"detail": "Invalid refresh token"}, status=400)