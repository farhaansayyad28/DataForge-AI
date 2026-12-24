def remove_duplicate(data):
    cleaned_data =data.drop_duplicates()
    return cleaned_data

def remove_missing_values(data):
    cleaned_data = data.dropna()
    return cleaned_data