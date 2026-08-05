from django.views.generic import ListView
from .models import FoodSpot, Category


class SpotListView(ListView):
    model = FoodSpot
    template_name = 'spots/spot_list.html'
    context_object_name = 'spots'

    def get_queryset(self):
        
        return FoodSpot.objects.filter(is_open=True)

    def get_context_data(self, **kwargs):
        
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context