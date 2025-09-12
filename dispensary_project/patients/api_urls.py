from rest_framework.routers import DefaultRouter
from .views import PatientViewSet, ProfileViewSet, AppointmentViewSet

router = DefaultRouter()
router.register(r'patients', PatientViewSet)
router.register(r'profiles', ProfileViewSet)
router.register(r'appointments', AppointmentViewSet)

urlpatterns = router.urls