from django.urls import path
from .views import StockViewSet
from rest_framework import routers

router = routers.DefaultRouter()
router.register('stocks', StockViewSet)

urlpatterns = router.urls