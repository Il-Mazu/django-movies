from rest_framework.routers import SimpleRouter

from movies.views import MovieViewSet, StreamingChannelViewSet

app_name = 'movies'

router = SimpleRouter()
router.register('movies', MovieViewSet, basename='movies')
router.register('streaming-channels', StreamingChannelViewSet, basename='streaming-channels')

urlpatterns = router.urls
