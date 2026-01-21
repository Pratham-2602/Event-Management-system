from rest_framework.routers import DefaultRouter
from .views import EventViewSet, RSVPViewSet, ReviewViewSet

router = DefaultRouter()
router.register('events', EventViewSet)
router.register('rsvps', RSVPViewSet)
router.register('reviews', ReviewViewSet)

urlpatterns = router.urls
