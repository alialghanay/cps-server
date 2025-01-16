
def chart_formatter(queryset, label_key, value_key):
    """
    Utility function to format queryset results into a label-value structure.

    Args:
        queryset (QuerySet): The queryset to format.
        label_key (str): The key to use for the label.
        value_key (str): The key to use for the value.

    Returns:
        list: A list of dictionaries with 'label' and 'value' keys.
    """
    return [
        {"label": item[label_key], "value": item[value_key]} 
        for item in queryset
    ]