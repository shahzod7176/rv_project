from apps.models import Table
from rest_framework import mixins, viewsets
from rest_framework.permissions import IsAuthenticated
from api.serializers.list_table import ListTableSerializer


class TableListViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    serializer_class = ListTableSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Table.objects.order_by('id')

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
