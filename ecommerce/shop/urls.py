from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, PurchaseView, TranscationView

router = DefaultRouter()
router.register('products', ProductViewSet)


urlpatterns = [
    path('purchase/', PurchaseView.as_view()),
    path('transaction/', TranscationView.as_view())
]

urlpatterns += router.urls