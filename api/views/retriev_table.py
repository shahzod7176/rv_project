from apps.models import Table
from django.db.models import F
from rest_framework import viewsets, mixins
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from api.serializers.retriev_table import RetrieveTableSerializer



class RetrieveTableViewSet(mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    serializer_class = RetrieveTableSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Table.objects.order_by('id')

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        Table.objects.filter(pk=instance.pk).update(views=F('views') + 1)
        instance.refresh_from_db(fields=['views'])
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
