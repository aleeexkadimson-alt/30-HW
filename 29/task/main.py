print()
def get_passed(scores, threshold=60):
    passed = []

    for i in scores:
        if i >= threshold:
            passed.append(i)

    return passed

scores = [59,60,85,60,100]

default_result = get_passed(scores)
custom_result = get_passed(scores,85)
print("Default threshold:", default_result)
print("Custom threshold:", custom_result)
print("Original scores:", scores)
print()