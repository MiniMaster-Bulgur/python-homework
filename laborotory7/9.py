def flatten_list(data):
    result = []
    for item in data:
        if type(item) == list:
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result

print(flatten_list([1, [2, [3, 4]], 5]))

