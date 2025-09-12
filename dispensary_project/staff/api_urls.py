from rest_framework.routers import DefaultRouter
from .views import StaffViewSet, DepartmentViewSet

router = DefaultRouter()
router.register(r'staff', StaffViewSet)
router.register(r'departments', DepartmentViewSet)

urlpatterns = router.urls