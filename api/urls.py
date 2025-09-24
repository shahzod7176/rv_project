from rest_framework import routers
from django.urls import path, include
from api.views.list_table import TableListViewSet
from api.views.retriev_table import RetrieveTableViewSet

router = routers.DefaultRouter()

router.register("retrieve-table", RetrieveTableViewSet,
                basename="retrieve-table")
router.register("list-table", TableListViewSet,
                basename="list-table")

urlpatterns = [
    path("", include(router.urls)),
]
