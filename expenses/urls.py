from rest_framework.routers import DefaultRouter
from .views import ExpenseView

router=DefaultRouter()
router.register("expenses",ExpenseView,basename="expense")
urlpatterns=router.urls