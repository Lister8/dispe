from rest_framework.routers import DefaultRouter
from .views import InvoiceViewSet, PaymentViewSet  # Only import what exists

router = DefaultRouter()
router.register(r'invoices', InvoiceViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = router.urls