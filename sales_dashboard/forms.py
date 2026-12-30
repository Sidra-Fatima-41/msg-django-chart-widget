
from django import forms


class DashboardRangeForm(forms.Form):

    months = forms.TypedChoiceField(
        choices=[
            (3, "Last 3 Months"),
            (6, "Last 6 Months"),
            (12, "Last 12 Months"),
        ],
        coerce=int,
        initial=6,
        required=True,
        error_messages={
            "required": "Please select a date range.",
            "invalid_choice": "Select 3, 6 or 12 months.",
        }
    )
