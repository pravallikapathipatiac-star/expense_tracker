from rest_framework import serializers
from .models import Expense

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model=Expense
        fields="__all__"
    def validate_amount(self,amount):
        if amount<0:
            raise serializers.ValidationError("amount must be greater than 0")
        return amount
                

