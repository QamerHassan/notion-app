from rest_framework.routers import DefaultRouter
from .views import WorkspaceViewSet, PageViewSet

app_name = 'pages'

router = DefaultRouter()
router.register(r'workspaces', WorkspaceViewSet, basename='workspace')
router.register(r'pages', PageViewSet, basename='page')

urlpatterns = router.urls
