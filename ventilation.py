def smoke(x):
    if x <= 0.1: return 4*x
    if x <= 0.3: return 2*x + 0.2
    if x <= 0.5: return 1.7 - 3*x
    if x <= 0.7: return 3.5*x - 1.55
    if x <= 0.9: return 1.6 - x
    return 7 - 7*x

def controller(x):
    if not 0 <= x <= 1:
        raise ValueError("Уровень дыма должен быть от 0 до 1")
    heights = [max(0, 1 - 2*x), smoke(x), max(0, 2*x - 1)]
    centers = [10, 50, 90]
    mean = sum(h*y for h, y in zip(heights, centers)) / sum(heights)
    peak = centers[heights.index(max(heights))]
    return heights, mean, peak
